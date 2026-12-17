"""Regenerate a PNG for the report from the exact coordinate CSV."""
from pathlib import Path
import csv
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

ROOT = Path(__file__).resolve().parents[1]
with (ROOT / "construction/rectangular24_coordinates.csv").open(newline="") as f:
    rows = [tuple(map(int, (r["id"], r["x"], r["y"], r["width"], r["height"]))) for r in csv.DictReader(f)]
colors = {1: "#1F4D87", 3: "#E9BC42", 6: "#BB3C34", 11: "#E9BC42",
          14: "#BB3C34", 17: "#1F4D87", 20: "#BB3C34", 22: "#E9BC42", 24: "#1F4D87"}
fig, ax = plt.subplots(figsize=(10, 8.8), facecolor="white")
fig.subplots_adjust(left=.055, right=.945, top=.90, bottom=.075)
for i, x, y, w, h in rows:
    color = colors.get(i, "#F2EFE6")
    ax.add_patch(Rectangle((x, y), w, h, facecolor=color, edgecolor="#1D2430", linewidth=1.3))
    ax.text(x+w/2, y+h/2, str(i), ha="center", va="center", fontsize=10.7,
            color="white" if color in ("#1F4D87", "#BB3C34") else "#171C25", fontweight="bold")
ax.set_xlim(0,16128)
ax.set_ylim(13200,0)
ax.set_aspect("equal")
ax.axis("off")
fig.suptitle("A 24-piece strictly rectangular perfect partition", y=.97, fontsize=17, fontweight="bold")
fig.text(.5,.925,"Canvas 16,128 × 13,200  |  Every tile has area 8,870,400",ha="center",fontsize=11.2)
fig.text(.5,.037,"Integer sides. No square tiles. No congruent pair, including after rotation.",ha="center",fontsize=10.6)
fig.savefig(ROOT / "paper/Strictly_Rectangular_Mondrian_24.png", dpi=220)
plt.close(fig)
