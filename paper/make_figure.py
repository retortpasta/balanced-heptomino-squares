"""Draw the three certified packings. Run from any directory with Matplotlib."""
import json
from pathlib import Path
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.collections import PatchCollection
from matplotlib.patches import Polygon, Rectangle

PAPER = Path(__file__).resolve().parent
sys.path.insert(0, str(PAPER.parent))
from verify import LEFT_ARM_ROW, tile_cells


def contour(cells):
    """Trace the outside of one simply connected grid tile."""
    boundary = set()
    for x, y in cells:
        vertices = [(x, y), (x + 1, y), (x + 1, y + 1), (x, y + 1)]
        for a, b in zip(vertices, vertices[1:] + vertices[:1]):
            if (b, a) in boundary:
                boundary.remove((b, a))
            else:
                boundary.add((a, b))
    next_vertex = dict(boundary)
    start = min(next_vertex)
    points = [start]
    while next_vertex[points[-1]] != start:
        points.append(next_vertex[points[-1]])
    return points


def main():
    data = json.loads((PAPER.parent / "certificates.json").read_text())
    figure, axes = plt.subplots(1, 3, figsize=(7.0, 2.7))
    figure.subplots_adjust(left=.01, right=.99, bottom=.17, top=.99, wspace=.075)
    palette = ("#24566d", "#6e9b9c", "#bf783e", "#687b94")
    limit = max(d["block_side"] * len(d["sheets"]) for d in data.values())
    for axis, name in zip(axes, LEFT_ARM_ROW):
        case = data[name]
        s, sheets = case["block_side"], case["sheets"]
        q = len(sheets)
        side = q * s
        shapes, colors = [], []
        for row in range(q):
            for col in range(q):
                for i, placement in enumerate(sheets[(row + col) % q]):
                    points = [(x + s * col, y + s * row)
                              for x, y in contour(tile_cells(name, placement))]
                    shapes.append(Polygon(points, closed=True))
                    colors.append(palette[i % len(palette)])
        axis.add_collection(PatchCollection(shapes, facecolors=colors,
                                            edgecolors="white", linewidths=.13))
        for idx in range(1, q):
            axis.axhline(idx * s, color="#283b47", linewidth=.35)
            axis.axvline(idx * s, color="#283b47", linewidth=.35)
        axis.add_patch(Rectangle((0, 0), side, side, facecolor="none",
                                 edgecolor="#283b47", linewidth=.7))
        pad = .5 * (limit - side)
        axis.set_xlim(-pad - .5, side + pad + .5)
        axis.set_ylim(side + pad + .5, -pad - .5)
        axis.set_aspect("equal")
        axis.set_axis_off()
        copies = q * sum(map(len, sheets))
        axis.text(.5, -.055, f"$P_{LEFT_ARM_ROW[name]}$   {side} × {side}   {copies} copies",
                  ha="center", va="top", transform=axis.transAxes, fontsize=9)
    figure.savefig(PAPER / "boards.pdf",
                   metadata={"Title": "Three balanced heptomino packings",
                             "Author": "Yusuke Saito", "CreationDate": None})
    plt.close(figure)


if __name__ == "__main__":
    main()
