"""Forgetting curve: Ebbinghaus (1885) vs. replication by Murre & Dros (2015)."""
import csv
from style import setup, save, note, C, DATA

rows = [r for r in csv.DictReader(l for l in open(DATA / "gehirn-vergessenskurve.csv", encoding="utf-8") if not l.startswith("#"))]
x = [float(r["stunden"]) for r in rows]
fig, ax = setup()
ax.plot(x, [float(r["ebbinghaus"]) * 100 for r in rows], "o-", color=C["accent"], label="Ebbinghaus (1885)")
ax.plot(x, [float(r["dros"]) * 100 for r in rows], "s--", color=C["accent2"], label="Wiederholung 2015 (Murre & Dros)")
ax.set_xscale("log")
ax.set_xticks(x)
ax.set_xticklabels([r["intervall"] for r in rows])
ax.minorticks_off()
ax.tick_params(axis="x", labelsize=8)
ax.set_ylim(0, 65)
ax.set_ylabel("Ersparnis beim Neulernen (%)")
ax.set_xlabel("Zeit seit dem Lernen (logarithmische Achse)")
ax.set_title("Die Vergessenskurve – 130 Jahre später noch gültig")
ax.legend(loc="upper right")
note(fig, "Quelle: Murre & Dros (2015), PLOS ONE, Tabelle 3. Ersparnis = wie viel Lernzeit beim zweiten Lernen gespart wird.")
save(fig, "gehirn-vergessenskurve")
