"""Example weekly time budget of a technical-school student (168 h), assumptions in chapter 5."""
import csv
from style import setup, save, note, C, DATA

rows = [r for r in csv.DictReader(l for l in open(DATA / "zeit-wochenbudget.csv", encoding="utf-8") if not l.startswith("#"))]
labels = [r["posten"] for r in rows][::-1]
vals = [float(r["stunden"]) for r in rows][::-1]
colors = [C["accent3"]] + [C["muted"]] * (len(vals) - 2) + [C["accent"]]
fig, ax = setup(6.0, 3.3)
bars = ax.barh(labels, vals, color=colors, height=0.62)
for b, v in zip(bars, vals):
    ax.text(v + 0.8, b.get_y() + b.get_height() / 2, f"{v:.1f} h".replace(".0 h", " h").replace(".", ","), va="center", fontsize=8.5, color=C["ink"])
ax.set_xlabel("Stunden pro Woche (von 168)")
ax.set_xlim(0, 75)
ax.grid(axis="y", visible=False)
ax.set_title("Wohin die 168 Stunden einer Schulwoche gehen")
note(fig, "Beispielrechnung mit den Annahmen aus Kapitel 5 – trag deine eigenen Zahlen in die Vorlage ein.")
save(fig, "zeit-wochenbudget")
