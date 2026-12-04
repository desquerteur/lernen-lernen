"""Habit formation: illustrative asymptotic curves reaching 95 % of the plateau after 18, 66 and 254 days (Lally et al. 2010)."""
import csv
import numpy as np
from style import setup, save, note, C, DATA

rows = [r for r in csv.DictReader(l for l in open(DATA / "zeit-gewohnheit.csv", encoding="utf-8") if not l.startswith("#"))]
t = np.linspace(0, 260, 400)
fig, ax = setup(6.0, 3.3)
for r, col in zip(rows, [C["accent3"], C["accent"], C["accent2"]]):
    t95 = float(r["tage_bis_95_prozent"])
    k = np.log(20) / t95
    y = 100 * (1 - np.exp(-k * t))
    ax.plot(t, y, color=col, linewidth=2, label=f"{r['fall']}: {t95:.0f} Tage")
    ax.plot([t95], [95], "o", color=col, markersize=5)
ax.axvline(84, color=C["muted"], linestyle="--", linewidth=1)
ax.text(87, 70, "Studie endete\nnach 84 Tagen", fontsize=7.5, color=C["muted"])
ax.axvline(21, color=C["warn"], linestyle=":", linewidth=1)
ax.text(23, 30, "Mythos\n„21 Tage“", fontsize=7.5, color=C["warn"])
ax.set_xlabel("Tage, an denen du das Verhalten täglich wiederholst")
ax.set_ylabel("Automatisierung (% des Endwerts)")
ax.set_ylim(0, 105)
ax.set_xlim(0, 260)
ax.legend(loc="lower right", fontsize=8)
ax.set_title("Wie lange eine neue Gewohnheit braucht")
note(fig, "Modellkurven (Form wie in Lally et al. 2010), keine Rohdaten. Punkte: 95 % des Endwerts erreicht.")
save(fig, "zeit-gewohnheit")
