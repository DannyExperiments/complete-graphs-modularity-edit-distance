# Reproducibility

From a clean checkout, use Python 3.10 or newer for the repository checks and both exact calculations. They use the Python standard library.

    python3 -I scripts/verify_repository.py
    python3 -I scripts/check_presentation.py
    python3 -I verification/check.py

The [verification guide](verification/README.md) explains the distinct algorithms and shows the full histograms. The manuscript is built from its sources with LaTeX and BibTeX. From the paper directory run:

    latexmk -pdf -interaction=nonstopmode -halt-on-error manuscript.tex

The GitHub PDF workflow compiles the document in a fresh Ubuntu job and checks its log. The digest ledger covers the distributed PDF. Rebuild output may vary across TeX environments.
