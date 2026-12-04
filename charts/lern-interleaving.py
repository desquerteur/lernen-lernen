"""Interleaved vs. blocked maths practice: Rohrer, Dedrick & Stershic (2015)."""
import csv
from style import setup, save, note, C, DATA

rows = [r for r in csv.DictReader(l for l in open(DATA / "lern-interleaving.csv", encoding="utf-8") if not l.startswith("#"))]
fig, ax = setup(h=3.0)
idx = range(len(rows))
w = 0.38
b1 = ax.bar([i - w / 2 for i in idx], [int(r["blockweise"]) for r in rows], w, color=C["accent2"], label="Blockweise geübt (ein Aufgabentyp pro Blatt)")
b2 = ax.bar([i + w / 2 for i in idx], [int(r["gemischt"]) for r in rows], w, color=C["accent"], label="Gemischt geübt (Interleaving)")
for bars in (b1, b2):
    for b in bars:
        ax.text(b.get_x() + b.get_width() / 2, b.get_height() + 1.5, f"{b.get_height():.0f} %", ha="center", fontsize=8.5, color=C["ink"])
ax.set_xticks(list(idx))
ax.set_xticklabels([f"Test nach {r['test_nach']}" for r in rows])
ax.set_ylim(0, 118)
ax.set_yticks(range(0, 101, 20))
ax.set_ylabel("Richtig gelöst (%)")
ax.set_title("Gemischt üben: Der Vorsprung wächst mit der Zeit")
ax.legend(loc="upper right", fontsize=8)
ax.grid(axis="x", visible=False)
note(fig, "Quelle: Rohrer, Dedrick & Stershic (2015), 126 Schüler:innen der 7. Schulstufe, Mathematik.")
save(fig, "lern-interleaving")
