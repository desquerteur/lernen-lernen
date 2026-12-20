"""Generate book/12-vorlagen.md (fill-in templates for A4 print and HTML).

Usage: py -I tools/gen_templates.py book/12-vorlagen.md

Every template is a Pandoc fenced div `::: vorlage`; templates are separated by an
empty `::: seitenumbruch` div that the build turns into a page break (print) or a
spacer (web). Tables use separator lines longer than 72 characters so Pandoc
spreads them over the full text width with the relative widths given here.
"""
import sys

TAGE = ["Mo", "Di", "Mi", "Do", "Fr", "Sa", "So"]
BREAK = "::: seitenumbruch\n:::"


def table(headers, widths, rows, first_col=None):
    """Return a pipe table with `rows` empty body rows.

    widths: relative column widths (number of dashes before scaling).
    first_col: optional labels for the first column of the body rows.
    """
    total = sum(widths)
    scale = max(1, -(-80 // total))  # ceil(80 / total): separator > 72 chars
    sep = "|" + "|".join("-" * (w * scale) for w in widths) + "|"
    out = ["| " + " | ".join(headers) + " |", sep]
    for i in range(rows):
        cells = [" "] * len(headers)
        if first_col and i < len(first_col):
            cells[0] = first_col[i]
        out.append("| " + " | ".join(cells) + " |")
    return "\n".join(out)


def vorlage(title, ident, intro, body):
    return f"::: vorlage\n## {title} {{#{ident}}}\n\n{intro}\n\n{body}\n:::"


INTRO = """# Vorlagen zum Ausfüllen {#vorlagen}

Hier sind alle Vorlagen, die im Buch vorkommen. Sie sind für **A4** gemacht: Jede Vorlage beginnt auf einer neuen Seite. Für die Zeitinventur brauchst du beide Tageshälften und die Auswertung. Druck dir so viele Kopien, wie du brauchst, und heft sie in einen Ordner. Nach ein paar Monaten hast du dann dein eigenes Nachschlagewerk darüber, was *bei dir* funktioniert.

Ein paar Hinweise:

- **Mit Bleistift ausfüllen.** Pläne ändern sich, und das ist gut so.
- **Kein Drucker?** Die Tabellen lassen sich schnell in ein Heft abzeichnen oder aus der Web-Version in eine Tabellenkalkulation kopieren.
- **Alles gehört in einen Ordner:** Stundenplan, Wochenplan und Lern- und Schlafplan vorne, die Logs und Tagebücher dahinter. So findest du alles wieder, wenn du nachschauen willst, welche Methode im letzten Halbjahr gut funktioniert hat.

| Vorlage | Wofür | Kapitel |
|---|---|---|
| [Stundenplan](#vorlage-stundenplan) | Fixe Termine der Woche | – |
| [Wochenplan](#vorlage-wochenplan) | Lernblöcke, Freizeit und Termine planen | [5](#zeit) |
| [Zeitinventur](#vorlage-zeitinventur) | [Vorher schätzen](#vorlage-zeitinventur-auswertung), eine Woche mitschreiben, dann zur [Auswertung](#vorlage-zeitinventur-auswertung) | [5](#zeit-inventur) |
| [Lern- und Schlafplan](#vorlage-lern-schlafplan) | Schlafzeiten, Bus und Lernblöcke pro Tag | [3](#schlaf), [4](#bus) |
| [Methoden-Log](#vorlage-methoden-log) | Jede Lerneinheit kurz festhalten | [2](#lernmethoden) |
| Schlaftagebuch | [Woche 1](#vorlage-schlaftagebuch-1): beobachten. [Woche 2](#vorlage-schlaftagebuch-2): eine Sache ändern. | [3](#schlaftagebuch) |
| [Technik-Tester](#vorlage-technik-tester) | Techniken testen und bewerten | [7](#technik-tabelle) |
| [Wochenrückblick](#vorlage-wochenrueckblick) | Jeden Sonntag 15 Minuten auswerten | [5](#zeit) |
| [Partnerblatt](#vorlage-muendlich) | Heute zu zweit, morgen allein | [10](#muendlich) |"""


def build():
    parts = [INTRO]

    # 1 Stundenplan
    stunden = [f"{i}." for i in range(1, 11)]
    parts.append(vorlage(
        "Stundenplan", "vorlage-stundenplan",
        "Trag deine Schulstunden ein, dazu fixe Termine wie Training oder Musikschule. "
        "Das ist die Grundlage für alle anderen Pläne.\n\n"
        "Schuljahr: ______________ · Halbjahr: ______",
        table(["Std.", "Zeit", "Mo", "Di", "Mi", "Do", "Fr"], [4, 6, 8, 8, 8, 8, 8], 10, stunden)
        + "\n\n**Fixe Termine nach der Schule:**\n\n"
        + table(["Tag", "Was", "Von – bis", "Wo"], [3, 12, 6, 8], 7, TAGE)))

    # 2 Wochenplan
    slots = [f"{h:02d}:00" for h in range(6, 23)]
    parts.append(vorlage(
        "Wochenplan", "vorlage-wochenplan",
        "Woche vom ________ bis ________. Erst Schule und Fixtermine eintragen, dann **Freizeit**, "
        "dann Lernblöcke mit Fach und Methode (z. B. „Mathe – gemischte Aufgaben“). "
        "Bus-Zeiten mit **B** markieren, geplanten Schlaf mit **S**.",
        table(["Zeit"] + TAGE, [4, 5, 5, 5, 5, 5, 5, 5], len(slots), slots)
        + "\n\n**Wichtigste Termine dieser Woche (Tests, Abgaben):** "
        "____________________________________________"))

    # 3 Zeitinventur + Auswertung
    half = [f"{h:02d}:{m:02d}" for h in range(6, 23) for m in (0, 30)]
    parts.append(vorlage(
        "Zeitinventur", "vorlage-zeitinventur",
        "**06:00 bis 14:30 Uhr** · Woche vom __________\n\n"
        "Schätz vor der Woche deine Stunden in [12.4](#vorlage-zeitinventur-auswertung). "
        "Jede Zeile gilt ab der Uhrzeit für eine halbe Stunde. Trag gleich das Kürzel für deine "
        "Hauptbeschäftigung ein, auch wenn du zwei Dinge gleichzeitig machst ([Kapitel 5](#zeit-inventur)). "
        "**S** Schlaf · "
        "**Sch** Schule · **W** Schulweg · **E** Essen & Körperpflege · **L** Lernen & Hausübung · "
        "**P** Pflichten · **F** Freizeit · **H** Handy ohne Ziel",
        table(["Zeit"] + TAGE, [4] * 8, 17, half[:17])
        + "\n\n" + BREAK + "\n\n**Zeitinventur · 14:30 bis 23:00 Uhr** · Woche vom __________\n\n"
        + table(["Zeit"] + TAGE, [4] * 8, 17, half[17:])
        + "\n\n**23:00 bis 06:00 Uhr:** Notier auf einem Extrablatt für jede Nacht ab Montag "
        "Kürzel und Dauer, z. B. Mo auf Di: H 0,5 h, S 6,5 h. Zusammen sind das sieben Stunden."))
    kategorien = ["Schlaf", "Schule", "Schulweg", "Essen & Körperpflege", "Lernen & Hausübung",
                  "Pflichten", "Freizeit", "Handy ohne Ziel", "**Summe**"]
    parts.append(vorlage(
        "Zeitinventur: Auswertung", "vorlage-zeitinventur-auswertung",
        "Zähl für jede Kategorie die Kästchen beider Tabellen (je 0,5 Stunden). "
        "Addiere die Nachtstunden vom Extrablatt zur passenden Zeile: S zu Schlaf, H zu Handy. "
        "Kommst du nicht auf 168 Stunden? Prüf, ob etwas fehlt oder doppelt zählt.",
        table(["Kategorie", "Geschätzt (vorher)", "Gemessen", "Überraschung?"], [7, 5, 5, 11],
              len(kategorien), kategorien)
        + "\n\n**Die eine Sache, die ich nächste Woche ändere:** "
        "____________________________________________"))

    # 4 Lern- und Schlafplan
    parts.append(vorlage(
        "Lern- und Schlafplan", "vorlage-lern-schlafplan",
        "Dein Plan für eine typische Woche. Rechne die Schlafzeit **rückwärts von der Aufstehzeit**: "
        "Jugendliche brauchen 8 bis 10 Stunden (siehe [Kapitel 3](#schlaf)). Im Bus: **S** = schlafen "
        "(Wecker!), **L** = lernen (Abruffragen, Karten, Audio; siehe [Kapitel 4](#bus)).\n\n"
        "Mein Schlafbedarf: ____ Stunden · Feste Aufstehzeit: ______ · Licht aus spätestens: ______",
        table(["Tag", "Aufstehen", "Bus hin S/L", "Lernblock 1", "Lernblock 2", "Bus zurück S/L",
               "Handy weg ab", "Licht aus"], [3, 4, 4, 8, 8, 4, 4, 4], 7, TAGE)
        + "\n\n**Was ich im Bus lerne (Karten, Fragen, Audio):**\n\n"
        + table(["Fach", "Was genau", "Womit"], [5, 12, 8], 5)
        + "\n\n**Mein Plan B, wenn die Nacht zu kurz war:** "
        "____________________________________________"))

    # 5 Methoden-Log
    parts.append(vorlage(
        "Methoden-Log", "vorlage-methoden-log",
        "Nach jeder Lerneinheit eine Zeile, das dauert 20 Sekunden. **Wie gut:** 1 = hat nichts "
        "gebracht, 5 = saß danach richtig gut. Am besten am nächsten Tag kurz selbst abfragen und "
        "dann bewerten.",
        table(["Datum", "Methode", "Fach", "Min.", "Wie gut 1–5", "Notizen"], [4, 8, 5, 3, 4, 12], 16)))

    # 6 Schlaftagebuch, two weeks
    fragen = ["Ins Bett gegangen (Uhrzeit)", "Licht aus (Uhrzeit)", "Bis zum Einschlafen (ca. Min.)",
              "Nachts aufgewacht (wie oft)", "Davon wach (ca. Min. gesamt)", "Aufgewacht (Uhrzeit)",
              "Aufgestanden (Uhrzeit)", "Schlafqualität (1–5)", "Bus-Nap (ja/nein, Min.)",
              "Koffein nach 15 Uhr (ja/nein)", "Einschlaf-Technik", "Fit am Vormittag (1–5)"]
    for w in (1, 2):
        task = ("**Woche 1: nur beobachten**, nichts ändern." if w == 1 else
                "**Woche 2: genau eine Sache ändern.** Was ich ändere: ______________________________")
        tail = ("\n\n**Durchschnitt Woche 1:** Schlafdauer ____ h · Einschlafen ____ min · "
                "Fit am Vormittag ____" if w == 1 else
                "\n\n**Durchschnitt Woche 2:** Schlafdauer ____ h · Einschlafen ____ min · "
                "Fit am Vormittag ____\n\n**Vergleich mit Woche 1 – hat die Änderung geholfen?** "
                "____________________________________________")
        parts.append(vorlage(
            f"Schlaftagebuch – Woche {w}", f"vorlage-schlaftagebuch-{w}",
            "Jeden Morgen innerhalb einer Stunde nach dem Aufstehen ausfüllen, Schätzungen reichen. "
            "Die Fragen folgen dem *Consensus Sleep Diary* der Schlafforschung "
            "[@carney2012consensus], ergänzt um Bus, Koffein und Technik (siehe "
            f"[Kapitel 3](#schlaftagebuch)). {task}\n\nDatum Montag: __________",
            table(["Frage"] + TAGE, [10, 3, 3, 3, 3, 3, 3, 3], len(fragen), fragen) + tail))

    # 7 Technik-Tester
    parts.append(vorlage(
        "Technik-Tester", "vorlage-technik-tester",
        "Eine Technik pro Zeile, **eine neue pro Woche**. Die Techniken findest du in der "
        "[Nachschlagetabelle (Kapitel 7)](#technik-tabelle). **Ergebnis:** 5 = bleibt fix, "
        "4 = behalte ich, 3 = kein Unterschied, 2 = kaum Nutzen, 1 = gestrichen. Trag das Ergebnis "
        "auch in die Spalte „Mein Ergebnis“ der Tabelle ein.",
        table(["Technik", "Kap.", "Getestet von – bis", "Woran gemessen", "Ergebnis 1–5", "Bleibt?"],
              [10, 2, 6, 9, 4, 3], 16)))

    # 8 Wochenrückblick (questions as in chapter 5)
    fragen_rb = [
        "**1. Was hat funktioniert?** Welche Lernblöcke habe ich wirklich gemacht? Welche Methode hat sich gut angefühlt?",
        "**2. Was nicht?** Wo habe ich aufgeschoben, und woran lag es?",
        "**3. Wie habe ich geschlafen?** Schlafdauer im Schnitt, Bus-Schlaf, Müdigkeit am Vormittag.",
        "**4. Hatte ich genug Freizeit?** Wenn nein: War der Plan zu voll oder hat das Handy gefressen?",
        "**5. Was ändere ich nächste Woche?** *Eine* Sache, nicht fünf.",
    ]
    rows = []
    for q in fragen_rb:
        rows += [q, " "]
    parts.append(vorlage(
        "Wochenrückblick", "vorlage-wochenrueckblick",
        "Jeden Sonntag 15 bis 20 Minuten, direkt bevor du den neuen Wochenplan machst (siehe "
        "[Kapitel 5](#zeit)). Ergebnisse ins Methoden-Log und in den Technik-Tester übertragen.\n\n"
        "Woche vom ________ bis ________",
        table(["Frage", "Meine Antwort"], [9, 14], len(rows), rows)
        + "\n\n**Zahlen der Woche:** Lernblöcke geplant ____ / gemacht ____ · Schlaf im Schnitt "
        "____ h · Handyzeit im Schnitt ____ h/Tag"))

    # Keep tomorrow's question above the fold, the hints and answer below it.
    parts.append(vorlage(
        "Mündliche Prüfung: heute zu zweit, morgen allein", "vorlage-muendlich",
        "Fach: ____________________ · Üben am: ______________\n\n"
        "**Druckt für jeden ein Blatt einseitig aus.** Fangt unten an. Oben steht am Ende nur deine Frage für morgen.",
        table(["Meine neue Frage, ohne Tipp"], [1], 2)
        + "\n\n**Erst am Ende hier nach hinten falten.** Antworte morgen laut, bevor du das Blatt aufklappst.\n\n"
        "**Heute:** Einer fragt und wartet, ohne etwas vorzusagen. Der andere erklärt und sagt, wo er hängen bleibt. "
        "Wer erklärt hat, macht sich danach Notizen auf dem eigenen Blatt. Dann tauscht ihr die Rollen.\n\n"
        + table(["Unsere Runde", "Meine Notizen"], [4, 9], 6,
                ["Erste Frage", " ", "Das konnte ich allein", " ", "Hier hing ich", "Diese Nachfrage half"])
        + "\n\n**Ändert eine Bedingung**, wie beim Bus mit der Pause in [Kapitel 10](#muendlich). "
        "Oder fragt statt „Was heißt das?“ lieber „Woran erkennst du das in diesem Beispiel?“ "
        "Schreib deine neue Frage oben hin. Erarbeitet die Antwort zusammen. Seid ihr euch uneinig, schaut im Heft nach.\n\n"
        + table(["Zum Vergleichen: Antwort und Begründung"], [1], 2)
        + "\n\n**Morgen nach dem Aufklappen:** Was fehlte noch? ____________________"))

    return ("\n\n" + BREAK + "\n\n").join(parts) + "\n"


if __name__ == "__main__":
    text = build()
    with open(sys.argv[1], "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print(f"wrote {sys.argv[1]} ({len(text.split())} words)")
