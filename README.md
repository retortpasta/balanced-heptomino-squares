# Magic squares for three heptominoes

**Yusuke Saito** · 3 December 2026 · [Paper (PDF)](paper/main.pdf) · [日本語](README.ja.md)

Erich Friedman asked whether copies of a single seven-cell polyomino can be arranged inside a square so that every row and column contains the same number of occupied cells. His May 2007 problem page, updated on 22 November 2026, identifies three cases as unresolved. **All three admit such a packing.** Each construction uses one shape throughout, allows rotations and reflections, and leaves some cells empty. [Original problem and shapes](https://erich-friedman.github.io/mathmagic/0507.html) · [Conjecture 15](https://erich-friedman.github.io/mathmagic/unsolved.html)

| Piece in the source figure | Board | Copies | Cells in each row and column |
|---|---:|---:|---:|
| Left ($P_3$) | 42 × 42 | 132 | 22 |
| Middle ($P_2$) | 35 × 35 | 90 | 18 |
| Right ($P_1$) | 34 × 34 | 68 | 14 |

![Three individual tile shapes above their complete square packings](figures/packings.png)

**Minimum line counts.** Over squares of every possible side, the smallest positive common counts are **11, 18 and 14**, in source order. The left shape reaches 11 with 220 pieces on a [140 × 140 board](left-eleven.json); the other two already attain their minima in the table. The least **number of pieces** is a different optimization target. The middle piece needs exactly **90 copies** and the right piece exactly **68**. For the left piece only **110 or 132** can be minimal. The sole possible improvement on 132 is a 35 × 35 board with 22 occupied cells per line and 110 copies. Each tile consists of a five-cell vertical spine, one cell immediately right of its top cell, and one cell to the left at row 3, 2 or 1 respectively (counting from zero).

## How the construction works

Take the lists of row counts and column counts of a tile. Integer combinations of shifted and reversed lists can give a constant total. Matching a row list with a column list specifies a physical placement of a tile. Including the transpose of each placement balances both directions. The resulting placements can overlap if drawn on a single board.

Split the placements among **sheets** so that no two on one sheet overlap. Arrange the sheets cyclically in a square array of blocks. Each block row and block column contains every sheet once. Thus every row and column of the larger square has the required total, and the pieces are physically disjoint. The note proves that for a freely rotatable and reflectable polyomino the existence of some nonzero balanced rational profile certificate is equivalent to the existence of a finite square packing. The proof in the paper and the coordinate examples in the table can be checked separately.

## Check the boards

Run this from the repository root using Python 3 and its standard library.

```sh
python3 verify.py
python3 verify_profiles.py
python3 verify_minima.py
python3 verify_piece_bounds.py
```

The second command checks the integer identities in the paper’s table. The third verifies the optimal line counts. It enumerates how much of the next four lines has already been filled by earlier pieces. These four counts suffice because the longest projection spans five lines. A valid board must return to its initial state in both directions. For all 40 smaller positive line counts, the verifier excludes that possibility or proves an imbalance between long and short projections that cannot hold for both directions together.

The fourth command enumerates the possible long-profile counts for every board size and line count that could lower the stated piece bounds.

The [coordinate file](certificates.json) gives a block size, a target count and a list of sheets for each shape. Each tile is encoded by its top-left bounding-box offset and an orientation code. The low two bits reflect the coordinates in the piece's own bounding box. The third bit transposes the result. Block `(i,j)` receives sheet `(i+j) % q`, where `q` is the number of sheets. The checker expands every tile, tests containment and disjointness, and counts every row and every column on the full board.

## Sources and scope

- Friedman gives the rules, candidate shapes and updated status on his [May 2007 problem page](https://erich-friedman.github.io/mathmagic/0507.html).
- In October 2026 Vamshi Jandhyala ruled out a fourth, Z-shaped heptomino. He also reported feasible fractional relaxations for the other shapes and left their packing question open. This note supplies integral, nonoverlapping constructions for those three. [Research page](https://vamshij.com/research/math-magic-problems/) · [Preprint source](https://github.com/jvvk/mathematics/blob/main/math-magic-problems/paper/paper.tex)
- George Sicherman treats the variant requiring the union of all tiles to be edge-connected. [Connected Polyomino Magic Squares](https://sicherman.net/neq/neqcon.html)

This is an unrefereed research note. OpenAI Codex assisted with the mathematical argument, computation, and preparation of the material. The code is available under the [MIT license](LICENSE). The text, figures and coordinate certificates are available under [CC BY 4.0](LICENSE-docs).
