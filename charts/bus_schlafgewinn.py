"""Bus sleep gain per school year for different nap lengths (own calculation)."""
import csv
from style import setup, save, note, C, DATA

rows = [r for r in csv.DictReader(l for l in open(DATA / "bus-schlafgewinn.csv", encoding="utf-8") if not l.startswith("#"))]
mins = [r["minuten_pro_fahrt"] for r in rows]
year = [float(r["stunden_pro_schuljahr"]) for r in rows]

fig, ax = setup(6.0, 3.2)
colors = [C["muted"], C["accent"], C["muted"], C["muted"]]
bars = ax.bar([f"{m} min" for m in mins], year, color=colors, width=0.6)
for b, y, r in zip(bars, year, rows):
    ax.text(b.get_x() + b.get_width() / 2, y + 1.5, f"{y:.1f} h\n({float(r['stunden_pro_woche']):.2f} h/Woche)".replace(".", ","),
            ha="center", va="bottom", fontsize=8, color=C["ink"])
ax.set_ylabel("Stunden Schlaf pro Schuljahr")
ax.set_xlabel("Geschlafene Minuten pro Fahrt (nur Hinfahrt, 5 Fahrten/Woche)")
ax.set_ylim(0, max(year) * 1.3)
ax.grid(axis="x", visible=False)
ax.set_title("Was der Bus-Schlaf übers Jahr bringt")
note(fig, "Annahme: 38 Schulwochen (Schuljahr 2026/27, Bundeskanzleramt). Eigene Berechnung.")
save(fig, "bus-schlafgewinn")
