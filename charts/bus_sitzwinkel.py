"""Sleep in a seat vs. a flat seat by back angle (Roach et al. 2018)."""
import csv
import numpy as np
from style import setup, save, note, C, DATA

rows = [r for r in csv.DictReader(l for l in open(DATA / "bus-sitzwinkel.csv", encoding="utf-8") if not l.startswith("#"))]
labels = ["Gesamtschlaf", "Tiefschlaf", "REM-Schlaf"]
keys = ["gesamtschlaf_prozent", "tiefschlaf_prozent", "rem_prozent"]
x = np.arange(len(labels))
w = 0.36
fig, ax = setup(6.0, 3.3)
for i, (r, col) in enumerate(zip(rows, [C["accent2"], C["accent"]])):
    vals = [float(r[k]) for k in keys]
    bars = ax.bar(x + (i - 0.5) * w, vals, w, label=r["sitz"], color=col)
    for b, v in zip(bars, vals):
        txt = "≈ gleich" if v == 0 else f"{v:.0f} %"
        ax.text(b.get_x() + b.get_width() / 2, v - 3 if v < 0 else 2, txt, ha="center",
                va="top" if v < 0 else "bottom", fontsize=8, color=C["ink"])
ax.axhline(0, color=C["ink"], linewidth=0.8)
ax.set_xticks(x, labels)
ax.set_ylabel("Unterschied zum flachen Sitz (%)")
ax.set_ylim(-95, 12)
ax.grid(axis="x", visible=False)
ax.legend(loc="lower left")
ax.set_title("Je aufrechter, desto weniger Schlaf")
note(fig, "Quelle: Roach et al. 2018, n = 6, 4-h-Schlafgelegenheit am Nachmittag, Polysomnografie.")
save(fig, "bus-sitzwinkel")
