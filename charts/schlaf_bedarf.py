"""Recommended sleep duration by age (NSF 2015; AASM 2016 gives the same 8-10 h for 13-18 y)."""
import csv
from style import setup, save, note, C, DATA

rows = [r for r in csv.DictReader(l for l in open(DATA / "schlaf-bedarf.csv", encoding="utf-8") if not l.startswith("#"))]
fig, ax = setup(6.0, 2.9)
for i, r in enumerate(rows):
    lo, hi = float(r["min_h"]), float(r["max_h"])
    teen = r["gruppe"] == "Teenager"
    ax.barh(i, hi - lo, left=lo, height=0.55, color=C["accent"] if teen else C["muted"], alpha=1 if teen else 0.45)
    ax.text(hi + 0.15, i, f"{lo:.0f}–{hi:.0f} h", va="center", fontsize=9, color=C["ink"], fontweight="bold" if teen else "normal")
ax.set_yticks(range(len(rows)))
ax.set_yticklabels([f"{r['gruppe']}\n({r['alter']})" for r in rows])
ax.invert_yaxis()
ax.set_xlim(5, 12.5)
ax.set_xticks(range(5, 13))
ax.set_xlabel("Empfohlener Schlaf pro 24 Stunden (h)")
ax.axvline(8, color=C["warn"], lw=1, ls="--")
ax.text(8.08, -0.62, "8 h: Untergrenze für Teenager", color=C["warn"], fontsize=8, va="bottom")
ax.grid(axis="y", visible=False)
ax.set_title("Wie viel Schlaf brauchst du?", pad=16)
note(fig, "Quelle: National Sleep Foundation (Hirshkowitz et al., 2015); für 13–18 J. identisch AASM (Paruthi et al., 2016).")
save(fig, "schlaf-bedarf")
