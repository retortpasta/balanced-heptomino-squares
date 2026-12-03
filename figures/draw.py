"""Render the exact square packings from the JSON coordinate certificate."""

import json
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from verify import LEFT_ARM_ROW, tile_cells

PITCH = 5
BOARD_WIDTH = 420
PANEL = 470
INK = "#18344a"
PAPER = "#ffffff"
PALETTES = [
    ("#0d6570", "#36848c", "#50969c", "#2c747d"),
    ("#934824", "#ab613a", "#bd7853", "#9d5030"),
    ("#3d5281", "#546a9a", "#7084ae", "#455d8d"),
]


def font(size, bold=False):
    return ImageFont.truetype("DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf", size)


def draw():
    data = json.loads((ROOT / "certificates.json").read_text(encoding="utf-8"))
    canvas = Image.new("RGB", (PANEL * 3, 590), PAPER)
    pen = ImageDraw.Draw(canvas)
    for i, (name, arm) in enumerate(LEFT_ARM_ROW.items()):
        block_side = data[name]["block_side"]
        sheets = data[name]["sheets"]
        q = len(sheets)
        lines = data[name]["line_sum"]
        n = block_side * q
        copies = q * sum(map(len, sheets))
        origin = PANEL * i + 25
        palette = PALETTES[i]
        for x, y in tile_cells(name, [0, 0, 0]):
            pen.rectangle((origin + 13*x, 11 + 13*y, origin + 13*x + 11, 22 + 13*y), fill=palette[0])
        pen.text((origin + 54, 12), f"P{arm}  /  {name.capitalize()}", font=font(23, True), fill=INK)
        pen.text((origin + 54, 46), f"{n} × {n} board", font=font(16), fill=INK)
        board = Image.new("RGB", (n*PITCH, n*PITCH), "#f5f7f8")
        cells = ImageDraw.Draw(board)
        for by in range(q):
            for bx in range(q):
                for k, placement in enumerate(sheets[(bx + by) % q]):
                    color = palette[k % len(palette)]
                    outline = set(tile_cells(name, placement))
                    for x, y in outline:
                        a, b = (bx*block_side+x)*PITCH, (by*block_side+y)*PITCH
                        cells.rectangle((a, b, a+PITCH-1, b+PITCH-1), fill=color)
                        if (x-1, y) not in outline:
                            cells.line((a, b, a, b+PITCH-1), fill="#cfdcdf")
                        if (x, y-1) not in outline:
                            cells.line((a, b, a+PITCH-1, b), fill="#cfdcdf")
        board = board.resize((BOARD_WIDTH, BOARD_WIDTH), Image.Resampling.NEAREST)
        canvas.paste(board, (origin, 95))
        pen.rectangle((origin-1, 94, origin+BOARD_WIDTH, 95+BOARD_WIDTH), outline=INK)
        pen.text((origin, 528), f"{lines} filled cells per row and column", font=font(17, True), fill=INK)
        pen.text((origin, 557), f"{copies} congruent pieces", font=font(16), fill=INK)
    canvas.save(Path(__file__).with_name("packings.png"), optimize=True)


if __name__ == "__main__":
    draw()
