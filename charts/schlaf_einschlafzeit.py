"""Sleep onset latency in two experiments: Scullin et al. 2018 (to-do list) and Chang et al. 2015 (eReader)."""
import csv
from style import setup, save, note, C, DATA

rows = [r for r in csv.DictReader(l for l in open(DATA / "schlaf-einschlafzeit.csv", encoding="utf-8") if not l.startswith("#"))]
fig, ax = setup(6.0, 3.1)
ypos = [0, 1, 2.6, 3.6]
colors = [C["muted"], C["accent3"], C["accent2"], C["accent3"]]
for y, r, c in zip(ypos, rows, colors):
    v = float(r["minuten"])
    ax.barh(y, v, height=0.7, color=c)
    ax.text(v + 0.5, y, f"{v:.1f} min".replace(".", ","), va="center", fontsize=9, color=C["ink"])
ax.set_yticks(ypos)
ax.set_yticklabels([r["bedingung"] for r in rows])
ax.invert_yaxis()
ax.text(0, -0.75, "Schreiben vor dem Schlafen (Scullin et al., 2018; n = 57)", fontsize=8.5, color=C["muted"], fontweight="bold")
ax.text(0, 1.85, "Lesen vor dem Schlafen (Chang et al., 2015; n = 12)", fontsize=8.5, color=C["muted"], fontweight="bold")
ax.set_xlim(0, 32)
ax.set_xlabel("Durchschnittliche Einschlafzeit im Schlaflabor (Minuten)")
ax.grid(axis="y", visible=False)
ax.set_title("Zwei Experimente, je rund 9–10 Minuten Unterschied", pad=18)
note(fig, "Mittelwerte, gemessen mit Polysomnographie. Kleine Stichproben, junge Erwachsene – Richtwerte, keine Garantie.")
save(fig, "schlaf-einschlafzeit")
