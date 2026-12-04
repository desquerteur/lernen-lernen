"""When does a nap help, and for how long? Brooks & Lack (2006), benefit windows after waking.

The abstract gives start/end minutes for the 10- and 20-min naps and only the end (155 min) for the
30-min nap, which starts with sleep inertia. That row is drawn as a dashed outline so no start minute
is implied.
"""
import csv
from matplotlib.patches import Rectangle
from style import setup, save, note, C, DATA

rows = [r for r in csv.DictReader(l for l in open(DATA / "schlaf-nap-fenster.csv", encoding="utf-8") if not l.startswith("#"))]
fig, ax = setup(6.2, 3.0)
for i, r in enumerate(rows):
    end = r["nutzen_ende"]
    if r["traegheit"] == "1":
        ax.barh(i, float(end), left=0, height=0.5, facecolor=C["accent"], alpha=0.15,
                edgecolor=C["accent"], ls="--", lw=1)
        ax.add_patch(Rectangle((0, i - 0.25), 14, 0.5, facecolor="white", edgecolor=C["warn"], hatch="////", lw=0.8))
    elif end:
        s = float(r["nutzen_start"])
        ax.barh(i, float(end) - s, left=s, height=0.5, color=C["accent3"] if r["nap_min"] == "10" else C["accent"])
    ax.text(162, i, r["beschreibung"].replace("|", "\n"), va="center", fontsize=7.8, color=C["ink"])
ax.set_yticks(range(len(rows)))
ax.set_yticklabels([f"{r['nap_min']}-min-Nap" for r in rows])
ax.invert_yaxis()
ax.set_xlim(0, 300)
ax.set_xticks([0, 30, 60, 90, 120, 155])
ax.spines["bottom"].set_bounds(0, 180)
ax.set_xlabel("Minuten nach dem Aufwachen (getestet bis ca. 180 min)", loc="left")
ax.grid(axis="y", visible=False)
ax.set_title("Wann und wie lange hilft ein kurzer Nap?")
note(fig, "Quelle: Brooks & Lack (2006), n = 24 junge Erwachsene nach ~5 h Nachtschlaf. Schraffiert: Schlafträgheit direkt nach dem Nap.")
save(fig, "schlaf-nap-fenster")
