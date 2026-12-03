"""Expand and verify the three polyomino magic squares. Only Python is required."""

import json
from pathlib import Path

# Our coordinates follow the author's image, read left to right.
# The five-cell spine is x = 1, its right arm is at y = 0,
# and the location of the left arm distinguishes the three shapes.
LEFT_ARM_ROW = {"left": 3, "middle": 2, "right": 1}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def tile_cells(name, placement):
    """Decode [x, y, orientation] using the two reflections and transposition."""
    x, y, orientation = placement
    require(all(type(v) is int for v in placement), "nonintegral placement")
    require(0 <= orientation < 8, "unknown orientation")
    cells = [(1, i) for i in range(5)] + [(2, 0), (0, LEFT_ARM_ROW[name])]
    for dx, dy in cells:
        if orientation & 1:
            dx = 2 - dx
        if orientation & 2:
            dy = 4 - dy
        if orientation & 4:
            dx, dy = dy, dx
        yield x + dx, y + dy


def verify(name, data):
    side = data["block_side"]
    sheets = data["sheets"]
    count = data["line_sum"]
    require(type(side) is int and side > 0, "invalid block side")
    require(type(count) is int and count > 0, "invalid line sum")
    require(len(sheets) > 0 and all(sheets), "empty sheet")

    # Check local coordinates even where a spill could have landed in bounds
    # of the assembled board. The Latin-square rule uses each sheet once
    # in each block row and once in each block column.
    blocks = []
    for sheet in sheets:
        block = set()
        for placement in sheet:
            cells = set(tile_cells(name, placement))
            require(len(cells) == 7, "invalid tile")
            require(all(0 <= x < side and 0 <= y < side for x, y in cells),
                    "tile crosses a block boundary")
            require(block.isdisjoint(cells), "overlapping tiles")
            block.update(cells)
        blocks.append(block)

    k = len(sheets)
    occupied = set()
    for by in range(k):
        for bx in range(k):
            block = blocks[(bx + by) % k]
            occupied.update((bx * side + x, by * side + y) for x, y in block)
    size = k * side
    copies = k * sum(map(len, sheets))
    require(len(occupied) == 7 * copies, "total area mismatch")
    rows = [0] * size
    columns = [0] * size
    for x, y in occupied:
        rows[y] += 1
        columns[x] += 1
    require(rows == [count] * size, "row counts differ from the claim")
    require(columns == [count] * size, "column counts differ from the claim")
    print(f"{name:6s}  {size:3d} x {size:<3d}  {copies:4d} copies  {count:3d} cells per line")


def main():
    path = Path(__file__).with_name("certificates.json")
    data = json.loads(path.read_text(encoding="utf-8"))
    require(data.keys() == LEFT_ARM_ROW.keys(), "expected all three source shapes")
    for name in LEFT_ARM_ROW:
        verify(name, data[name])


if __name__ == "__main__":
    main()
