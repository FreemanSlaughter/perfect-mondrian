"""Draw the exact 42-tile witness and a magnified four-way junction.

Freeman Slaughter, University of South Florida, fslaughter@usf.edu
Requires matplotlib. The integer certificate, not the picture, is authoritative.
"""

import csv
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle


ROOT = Path(__file__).resolve().parent
COLORS = {12: "#db2925", 13: "#f5cf24", 35: "#175fc1", 39: "#ffffff"}
TEXT = {12: "white", 13: "#171717", 35: "white", 39: "#171717"}


def main():
    with (ROOT / "cross42.csv").open(newline="") as source:
        rows = [{key: int(value) for key, value in row.items()} for row in csv.DictReader(source)]
    record = json.loads((ROOT / "verification_results.json").read_text())[0]
    side = record["side_length"]
    crossing = record["four_way_junctions"][0]
    px, py = crossing["x"] / side, crossing["y"] / side
    fig = plt.figure(figsize=(14.8, 9.0), facecolor="white")
    ax = fig.add_axes([0.055, 0.17, 0.53, 0.70])
    zoom = fig.add_axes([0.66, 0.49, 0.27, 0.37])
    for target in (ax, zoom):
        for row in rows:
            i = row["id"]
            x, y, w, h = [row[key] / side for key in ("x", "y", "width", "height")]
            target.add_patch(Rectangle((x, y), w, h, facecolor=COLORS.get(i, "#ecebe7"),
                                       edgecolor="#161616", linewidth=1.1 if i in COLORS else 0.6))
        target.set_aspect("equal")
        target.scatter([px], [py], s=55, color="black", edgecolors="white", linewidths=1.2, zorder=10)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.set_xticks([0, 0.25, 0.5, 0.75, 1], ["0", "1/4", "1/2", "3/4", "1"])
    ax.set_yticks([0, 0.25, 0.5, 0.75, 1], ["0", "1/4", "1/2", "3/4", "1"])
    ax.set_xlabel("Horizontal coordinate / N", fontsize=11)
    ax.set_ylabel("Vertical coordinate / N", fontsize=11)
    for row in rows:
        i = row["id"]
        if i in COLORS:
            ax.text((row["x"] + row["width"] / 2) / side,
                    (row["y"] + row["height"] / 2) / side,
                    str(i), ha="center", va="center", fontsize=13, weight="bold", color=TEXT[i])
    ax.annotate("P", (px, py), xytext=(px - 0.05, py + 0.07), fontsize=14, weight="bold",
                arrowprops={"arrowstyle": "->", "lw": 1.3, "color": "#161616"})
    radius = 0.032
    zoom.set_xlim(px - radius, px + radius)
    zoom.set_ylim(py - radius, py + radius)
    zoom.set_xticks([])
    zoom.set_yticks([])
    zoom.set_title("Four rectangles meet at P", fontsize=16, pad=14)
    for i, dx, dy in [(12, -1, 1), (13, 1, 1), (39, -1, -1), (35, 1, -1)]:
        zoom.text(px + dx * radius / 2, py + dy * radius / 2, str(i), ha="center", va="center",
                  fontsize=22, weight="bold", color=TEXT[i])
    fig.text(0.5, 0.965, "A perfect Mondrian square with a four-way junction", ha="center",
             fontsize=25, weight="bold", color="#17222d")
    fig.text(0.5, 0.914, "42 equal-area rectangles, all pairwise noncongruent", ha="center", fontsize=17, color="#4b5661")
    fig.text(0.65, 0.40, "Exact normalized junction", fontsize=14, weight="bold", color="#17222d")
    fig.text(0.65, 0.345, r"$P/N = (5929/24225,\ 40375/56448)$", fontsize=17, color="#17222d")
    fig.text(0.65, 0.28, "Integer square side", fontsize=13, color="#4b5661")
    fig.text(0.65, 0.235, f"N = {side:,}", fontsize=15, weight="bold", color="#17222d")
    fig.text(0.65, 0.175, "Every tile has exact area N² / 42.", fontsize=13, color="#4b5661")
    fig.text(0.5, 0.085, "Verified with exact integers: all 861 tile pairs, complete coverage, equal areas, and distinct shapes.",
             ha="center", fontsize=12, color="#4b5661")
    fig.text(0.5, 0.04, "Global minimum remains open. Conditional piece-count bound: 27 ≤ k ≤ 42.",
             ha="center", fontsize=12, color="#4b5661")
    fig.savefig(ROOT / "cross42.png", dpi=180, facecolor="white")
    fig.savefig(ROOT / "cross42.svg", facecolor="white")
    plt.close(fig)


if __name__ == "__main__":
    main()
