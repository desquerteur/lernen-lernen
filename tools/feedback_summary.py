"""Aggregate a private Google Forms response-tab CSV locally. No network or raw text output."""
import argparse
import csv
import re
from collections import Counter
from pathlib import Path
from statistics import mean

EMAIL = "Deine E-Mail-Adresse"
NAV = "Wozu willst du mehr sagen?"
TRIED = "Was hast du ausprobiert?"
SIZE = "Wie passt die Länge für dich?"
FAVOURITE = "Welches Kapitel hat dir am besten gefallen?"
KEEP = "Was soll unbedingt so bleiben?"
TOPICS = ("Gehirn", "Lernmethoden", "Schlaf", "Bus", "Zeit", "Hilfsmittel", "Nachschlagen",
          "Wiederholen", "Aufholen", "Mündliche Prüfung", "Mitschrift", "Vorlagen", "Lesen und Drucken")
STAGES = ("Nur gelesen", "Ausprobiert, aber abgebrochen", "Einmal geschafft", "Nutze ich öfter",
          "Für mich nicht passend")
RATINGS = ["Wie gefällt dir das Buch insgesamt?", "Wie verständlich sind die Erklärungen?",
           "Wie hilfreich war das Buch für deinen Alltag?"]
METHODS = ("Selbstabfrage", "Wiederholen mit Abstand", "Aufgaben mischen", "Selbsterklären",
           "Gedächtnispalast", "Pomodoro", "Schlafroutine", "Lernen im Bus", "Zeitinventur",
           "Partnerübung", "Randfrage", "Noch nichts")
# Count each theme at most once per submission. These are review prompts, not verbatim quotes.
RULES = {
    "Beispiele": (r"beispiel|musterlösung", "Ein vollständiges Beispiel mit Lösung und Gegenprobe ergänzen."),
    "Selbstabfrage": (r"selbstabfrag|active recall|abfragen", "Eine Selbstabfrage mit verdeckter Lösung zeigen."),
    "Übungen": (r"aufgab|übung|üben", "Eine kurze Aufgabe mit Lösung zum Ausklappen anbieten."),
    "Erklärung": (r"versteh|unklar|erklär|kompliziert|begriff", "Den ersten unklaren Schritt in Alltagssprache erklären."),
    "Vorlagen": (r"vorlage|platz|zeilen|tabelle|ausfüll", "Auf A4 Probe ausfüllen und zu enge Felder vergrößern."),
    "Navigation": (r"such|link|verweis|finde|qr.code", "Vom Problem direkt zur passenden Seite verlinken."),
    "Umfang": (r"zu lang|kürzer|kürzen|wiederholt", "Dopplungen streichen und den Einstieg kürzen."),
    "Fächer": (r"mathe|physik|englisch|deutsch", "Die Methode an einem zweiten Schulfach vormachen."),
    "Lesbarkeit": (r"schrift|kontrast|handy|lesbar", "Lesbarkeit auf einem kleinen Bildschirm prüfen."),
}


def summary(path):
    with path.open(encoding="utf-8-sig", newline="") as src:
        reader = csv.DictReader(src)
        fields = reader.fieldnames or []
        required = {EMAIL, NAV, TRIED, SIZE, FAVOURITE, KEEP, *RATINGS}
        required.update(t + " · Wie weit bist du gekommen?" for t in TOPICS)
        if not required.issubset(fields) or len(set(fields)) != len(fields):
            raise ValueError("Check the response tab and header names; expected an unmodified CSV.")
        rows = list(reader)
    if any(None in r or None in r.values() or not r[EMAIL].strip() for r in rows):
        raise ValueError("Malformed response. Check the original sheet privately.")
    data = [r for r in rows if not r[NAV].startswith("Meine bisherigen Antworten")]
    print(f"Rückmeldungen: {len(data)} | Löschanfragen separat prüfen: {len(rows)-len(data)}")
    for question in RATINGS:
        scores = [int(r[question]) for r in data if r[question] in list("12345")]
        value = f"{mean(scores):.2f}/5" if scores else "–"
        print(f"{question} {value} (n={len(scores)})")
    for key, allowed in [(SIZE, ("Zu kurz", "Genau richtig", "Zu lang", "Je nach Kapitel verschieden")),
                         (TRIED, METHODS)]:
        counts = Counter(v for r in data for v in allowed if v in r[key].split(", "))
        print(key, f"(n={sum(bool(r[key]) for r in data)})",
              " | ".join(f"{k}: {v}" for k, v in counts.most_common()) or "–")
    fav = Counter(m[1] for r in data if (m := re.match(r"^([1-9]|1[0-2]) · ", r[FAVOURITE])))
    print("Lieblingskapitel:", " | ".join(f"Kap. {k}: {v}" for k, v in fav.most_common()) or "–")
    for topic in TOPICS:
        key = topic + " · Wie weit bist du gekommen?"
        counts = Counter(r[key] for r in data if r[key] in STAGES)
        if counts:
            print(f"{topic} (n={counts.total()}):", " | ".join(f"{k}: {v}" for k, v in counts.most_common()))
    for kind, keys in [
        ("Kritik", [k for k in fields if " · Wo war etwas unklar" in k]),
        ("Ideen", [k for k in fields if " · Was fehlt?" in k or k.startswith(("Was fehlt im Buch", "Wenn ich nur eine"))]),
        ("Beibehalten", [KEEP]),
    ]:
        texts = [" ".join(r[k] for k in keys).strip().lower() for r in data]
        counts = Counter(k for t in texts for k, (pattern, _) in RULES.items() if re.search(pattern, t))
        print(f"{kind} (n={sum(bool(t) for t in texts)}; Themen können sich überschneiden):")
        for topic, count in counts.most_common():
            hint = RULES[topic][1] if kind != "Beibehalten" else "Beim Überarbeiten erhalten."
            print(f"  {topic}: {count} – {hint}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", type=Path)
    summary(parser.parse_args().csv)
