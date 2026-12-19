"""Render the exact hexagon certificates. Requires matplotlib only.

Freeman Slaughter, University of South Florida, fslaughter@usf.edu
The picture is illustrative; verify.py checks the integer certificates.
"""

import csv
import json
import math
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.collections import PolyCollection


HERE = Path(__file__).resolve().parent
PALETTE = ["#b9d8e6", "#f0dfb9", "#cddcbd", "#edb7ae", "#d8c8e4", "#c5ded5"]


def cross(a, b):
    return a[0] * b[1] - a[1] * b[0]


def shares_edge(p, q):
    for i in range(4):
        a, b = p[i], p[(i + 1) % 4]
        e = (b[0] - a[0], b[1] - a[1])
        axis = 0 if e[0] else 1
        for j in range(4):
            c, d = q[j], q[(j + 1) % 4]
            f = (d[0] - c[0], d[1] - c[1])
            if cross(e, f) or cross(e, (c[0] - a[0], c[1] - a[1])):
                continue
            if max(min(a[axis], b[axis]), min(c[axis], d[axis])) < min(max(a[axis], b[axis]), max(c[axis], d[axis])):
                return True
    return False


def colors(polygons):
    graph = [set() for _ in polygons]
    for i in range(len(polygons)):
        for j in range(i):
            if shares_edge(polygons[i], polygons[j]):
                graph[i].add(j)
                graph[j].add(i)
    assigned = {}
    while len(assigned) < len(polygons):
        remaining = set(range(len(polygons))) - assigned.keys()
        vertex = max(remaining, key=lambda v: (len({assigned[w] for w in graph[v] if w in assigned}), len(graph[v]), -v))
        used = {assigned[w] for w in graph[vertex] if w in assigned}
        assigned[vertex] = next(c for c in range(len(PALETTE)) if c not in used)
    return [PALETTE[assigned[i]] for i in range(len(polygons))]


def read_polygons(path):
    with path.open(newline="", encoding="utf-8") as source:
        reader = csv.reader(source)
        next(reader)
        rows = [list(map(int, row)) for row in reader]
    return [[(row[1 + 2 * i], row[2 + 2 * i]) for i in range(4)] for row in rows]


def physical(point, side):
    x, y = point
    return ((x + y / 2) / side, math.sqrt(3) * y / (2 * side))


def plot_panel(ax, record, subtitle):
    side, count = record["side_length"], record["piece_count"]
    polygons = read_polygons(HERE / record["file"])
    collection = PolyCollection([[physical(v, side) for v in p] for p in polygons],
                                facecolors=colors(polygons), edgecolors="#25313c", linewidths=0.52)
    ax.add_collection(collection)
    outline = [(side, 0), (0, side), (-side, side), (-side, 0), (0, -side), (side, -side), (side, 0)]
    xs, ys = zip(*(physical(p, side) for p in outline))
    ax.plot(xs, ys, color="#25313c", linewidth=1.7)
    ax.set_aspect("equal")
    ax.set_xlim(-1.04, 1.04)
    ax.set_ylim(-0.91, 0.91)
    ax.axis("off")
    ax.set_title(f"{count} noncongruent parallelograms\n{subtitle}", fontsize=16, color="#18232d", pad=20, linespacing=1.6)
    ax.text(0.5, -0.045, f"Integer side length  N = {side:,}", ha="center", transform=ax.transAxes, fontsize=13, color="#263443")


def main():
    records = json.loads((HERE / "verification_results.json").read_text())
    records.sort(key=lambda record: record["piece_count"])
    subtitles = ["6 fewer pieces than the previous construction", "29 times smaller side than the previous construction"]
    for record, subtitle in zip(records, subtitles):
        fig, ax = plt.subplots(figsize=(9.6, 9.4))
        fig.subplots_adjust(left=0.055, right=0.945, top=0.82, bottom=0.15)
        fig.text(0.5, 0.965, "A perfect hexagonal partition", ha="center", fontsize=22, weight="bold", color="#18232d")
        plot_panel(ax, record, subtitle)
        fig.text(0.5, 0.08, "Equal areas • Integer lattice vertices • No congruent pair", ha="center", fontsize=11, color="#455462")
        fig.text(0.5, 0.045, f"Exact verification: {record['unordered_pairs_checked']:,} tile pairs checked. Global minimum remains open.", ha="center", fontsize=10, color="#5d6874")
        stem = f"hexagon_{record['piece_count']}_side{record['side_length']}"
        fig.savefig(HERE / f"{stem}.png", dpi=190, facecolor="white")
        fig.savefig(HERE / f"{stem}.svg", facecolor="white")
        plt.close(fig)
    fig, axes = plt.subplots(1, 2, figsize=(17.6, 9.2))
    fig.subplots_adjust(left=0.035, right=0.965, wspace=0.1, top=0.81, bottom=0.15)
    fig.text(0.5, 0.965, "Two improved perfect hexagonal partitions", ha="center", fontsize=25, weight="bold", color="#18232d")
    fig.text(0.5, 0.91, "Previous construction: 159 pieces, side 199,394,395,200", ha="center", fontsize=15, color="#455462")
    for ax, record, subtitle in zip(axes, records, subtitles):
        plot_panel(ax, record, subtitle)
    fig.text(0.5, 0.075, "Every piece has the same area. All vertices are integers in the triangular lattice. All shapes are distinct.", ha="center", fontsize=12, color="#455462")
    fig.text(0.5, 0.035, "Both constructions have exact coordinate certificates. Neither is claimed globally minimal.", ha="center", fontsize=11, color="#5d6874")
    fig.savefig(HERE / "hexagon_improvements_comparison.png", dpi=180, facecolor="white")
    fig.savefig(HERE / "hexagon_improvements_comparison.svg", facecolor="white")
    plt.close(fig)


if __name__ == "__main__":
    main()
