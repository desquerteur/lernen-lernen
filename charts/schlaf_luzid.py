"""Lucid dream induction: share of nights with a lucid dream (Aspy et al. 2017; Aspy 2020)."""
import csv
from style import setup, save, note, C, DATA

rows = [r for r in csv.DictReader(l for l in open(DATA / "schlaf-luzid.csv", encoding="utf-8") if not l.startswith("#"))]
fig, ax = setup(6.0, 3.2)
ypos = [0, 1, 2.4, 3.4, 4.8, 5.8]
colors = [C["muted"], C["accent"], C["accent"], C["accent"], C["accent3"], C["accent2"]]
for y, r, c in zip(ypos, rows, colors):
    v = float(r["prozent_naechte"])
    ax.barh(y, v, height=0.7, color=c)
    ax.text(v + 0.3, y, f"{v:.1f} %".replace(".", ","), va="center", fontsize=8.5, color=C["ink"])
ax.set_yticks(ypos)
ax.set_yticklabels([r["gruppe"] for r in rows], fontsize=8.2)
ax.invert_yaxis()
ax.set_xlim(0, 25)
ax.set_xlabel("Anteil der Nächte mit luzidem Traum (%)")
ax.grid(axis="y", visible=False)
ax.set_title("Luzides Träumen: lernbar, aber kein Schalter")
note(fig, "Quellen: Aspy et al. (2017), n = 169; Aspy (2020), n = 355. Selbstbericht per Traumtagebuch, interessierte Freiwillige.")
save(fig, "schlaf-luzid")
