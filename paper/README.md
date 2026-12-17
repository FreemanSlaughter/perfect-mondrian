# Report

The original editable LaTeX report is included here. To regenerate its illustration and compile the report from the repository root, install Matplotlib and a LaTeX distribution with the packages used in the source:

```sh
python3 figures/draw_rectangular24.py
cd paper
pdflatex Strictly_Rectangular_Mondrian_24.tex
pdflatex Strictly_Rectangular_Mondrian_24.tex
```

The generated PNG is a new rendering of the same exact coordinates. The original PDF and PNG are separately identified by hashes in [verification/original-artifacts.sha256](../verification/original-artifacts.sha256). The global minimality computation is not formalized in Lean.
