"""Optimal spacing gap vs. test delay: Cepeda et al. (2008)."""
import csv
from style import setup, save, note, C, DATA

rows = [r for r in csv.DictReader(l for l in open(DATA / "lern-wiederholabstand.csv", encoding="utf-8") if not l.startswith("#"))]
labels = ["1 Woche", "5 Wochen", "10 Wochen", "1 Jahr"]
fig, ax = setup()
vals = [int(r["optimaler_abstand_tage"]) for r in rows]
bars = ax.bar(range(len(rows)), vals, 0.55, color=C["accent"])
for b, r in zip(bars, rows):
    ax.text(b.get_x() + b.get_width() / 2, b.get_height() + 0.6,
            f"≈ {r['optimaler_abstand_tage']} Tage\n({r['anteil_prozent']} % der Zeit)", ha="center", fontsize=8.5, color=C["ink"])
ax.set_xticks(range(len(rows)))
ax.set_xticklabels([f"Test in\n{l}" for l in labels])
ax.set_ylim(0, 34)
ax.set_ylabel("Bester Abstand zur Wiederholung (Tage)")
ax.set_title("Je später die Prüfung, desto größer der beste Lernabstand")
ax.grid(axis="x", visible=False)
note(fig, "Quelle: Cepeda et al. (2008), n = 1.354, interpolierte optimale Abstände für freies Erinnern.")
save(fig, "lern-wiederholabstand")
