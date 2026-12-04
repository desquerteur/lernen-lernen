"""Shared chart style for the book. Usage:

    from style import setup, save, note, C
    fig, ax = setup()
    ...
    note(fig, "Quelle: Brooks & Lack 2006")
    save(fig, "nap-dauer")
"""
from pathlib import Path
import matplotlib
matplotlib.rcParams["svg.hashsalt"] = "lernen-lernen"

matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent.parent
FIG = ROOT / "figures"
DATA = ROOT / "data"

# Calm, print-safe palette (works in greyscale too)
C = {
    "ink": "#1d2330",
    "muted": "#6b7280",
    "grid": "#e5e7eb",
    "accent": "#1f6feb",   # main series
    "accent2": "#e8833a",  # comparison series
    "accent3": "#2f9e6b",  # positive/good
    "warn": "#c2410c",
    "paper": "#ffffff",
}
SERIES = [C["accent"], C["accent2"], C["accent3"], "#8b5cf6", C["muted"]]


def setup(w=6.0, h=3.4):
    plt.rcParams.update({
        "font.family": "DejaVu Sans",
        "font.size": 9.5,
        "axes.edgecolor": C["muted"],
        "axes.labelcolor": C["ink"],
        "axes.titlesize": 11,
        "axes.titleweight": "bold",
        "axes.titlelocation": "left",
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.grid": True,
        "grid.color": C["grid"],
        "grid.linewidth": 0.8,
        "xtick.color": C["muted"],
        "ytick.color": C["muted"],
        "legend.frameon": False,
        "svg.fonttype": "none",
        "pdf.fonttype": 42,
        "axes.prop_cycle": matplotlib.cycler(color=SERIES),
    })
    fig, ax = plt.subplots(figsize=(w, h), dpi=150)
    ax.set_axisbelow(True)
    return fig, ax


def note(fig, text):
    fig.text(0.01, 0.005, text, fontsize=7.5, color=C["muted"], ha="left", va="bottom")


def save(fig, name):
    FIG.mkdir(exist_ok=True)
    fig.tight_layout(rect=(0, 0.04, 1, 1))
    for ext in ("svg", "pdf", "png"):
        fig.savefig(FIG / f"{name}.{ext}", bbox_inches="tight", facecolor=C["paper"], metadata={"Date": None} if ext in ("svg", "pdf") else None)
    plt.close(fig)
