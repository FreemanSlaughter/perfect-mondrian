# A perfect lattice hexagon with 126 pieces

Side: 1,996,131,020,083,200 lattice edges. Exactly 126 equal-area, pairwise noncongruent parallelograms, divided among three 42-tile rhombi. This is a piece-count improvement over the 153-piece construction, not a smallest-side improvement or a minimality proof.

Run `python3 ../improvements/verify.py hexagon-126.csv` with Python 3; no third-party dependencies are required. The verifier is Freeman Slaughter's [published independent checker](https://github.com/FreemanSlaughter/perfect-mondrian/blob/main/hexagon/improvements/verify.py). The coordinates are exact integers; the SVG is just a drawing.

The three square panels are Mia Müßig's side-213,102,489,600 square and the side-20,055,974,400 and side-26,335,108,800 hidden-block squares in [Victor Tao's catalogue](https://github.com/platers/mondrian-problem/blob/9d2c7c69972b861fa1f1e8fc67d01ccae348d052/perfect/extensions/frames/README.md). The construction transposes only the 27-tile block of the third board in normalized coordinates before stretching back. It then uses the existing three-rhombus construction.

To regenerate: get [irreducible.json](https://raw.githubusercontent.com/platers/mondrian-problem/9d2c7c69972b861fa1f1e8fc67d01ccae348d052/perfect/catalogue/irreducible.json), [inset25.csv](https://raw.githubusercontent.com/platers/mondrian-problem/9d2c7c69972b861fa1f1e8fc67d01ccae348d052/perfect/inset25.csv), and [inset27.csv](https://raw.githubusercontent.com/platers/mondrian-problem/9d2c7c69972b861fa1f1e8fc67d01ccae348d052/perfect/inset27.csv) and place them alongside the generator. Run `python3 generate126.py > replay.csv`. The replay was verified byte-for-byte against the bundled certificate.
