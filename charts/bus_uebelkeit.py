"""Motion sickness in coach passengers (Turner & Griffin 1999)."""
import csv
from style import setup, save, note, C, DATA

rows = [r for r in csv.DictReader(l for l in open(DATA / "bus-uebelkeit.csv", encoding="utf-8") if not l.startswith("#"))]
labels = [r["gruppe"] for r in rows][::-1]
vals = [float(r["prozent"]) for r in rows][::-1]
colors = [C["accent3"], C["warn"], C["muted"], C["muted"], C["accent"]]
fig, ax = setup(6.0, 3.0)
bars = ax.barh(labels, vals, color=colors, height=0.6)
for b, v in zip(bars, vals):
    ax.text(v + 0.6, b.get_y() + b.get_height() / 2, f"{v:.1f} %".replace(".", ","), va="center", fontsize=8.5, color=C["ink"])
ax.set_xlabel("Anteil der Fahrgäste (%)")
ax.set_xlim(0, 42)
ax.grid(axis="y", visible=False)
ax.set_title("Reiseübelkeit im Bus – und was die Sicht nach vorne ändert")
note(fig, "Quelle: Turner & Griffin 1999, Befragung von 3 256 Reisebus-Fahrgästen auf 56 Fahrten.")
save(fig, "bus-uebelkeit")
