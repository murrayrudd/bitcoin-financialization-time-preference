# Reproducing both analyses

Use Python 3.12 and a fresh virtual environment. Run from the extracted repository root. On Windows, `py -3.12` can replace `python`. Keep assertions enabled (do not use `-O`). Only installation requires network access.

~~~bash
python -m pip install -r requirements.txt
python scripts/verify_package.py
python scripts/reproduce.py --full --figures
~~~

| Command or option | Checks |
| --- | --- |
| `python scripts/verify_package.py` | SHA-256 of every listed file, plus byte identity of the November plotting inputs and corresponding result tables. |
| `python scripts/reproduce.py` | Original numerical tests and a direct comparison of the pooled restriction with the original solver. |
| `--full` | Regenerates all 16 November and 26 December CSVs, checks numerical results and table labels, and verifies the review counts. Includes the two plots produced by the manuscript calculations. |
| `--full --figures` | Also rebuilds the remaining plots and checks all 12 November and 11 December exports, including the earlier diagram. The author’s [Figure 1](../expanded/Figure-1.emf) is a supplied drawing. |

The driver uses temporary copies, excludes the saved result CSVs from full regeneration, and prints a JSON report to standard output. A failed check exits with an error. Numerical table comparisons use relative tolerance 1e-9 and absolute tolerance 1e-11. Figure exports are checked for successful generation, not byte identity. Rendering and PDF dates can differ across systems.

**December:** [Table and figure guide](../expanded/README.md). The separate activity model and integrated driver use the November code included here. No second download is required.

**November:** [Manuscript map](MANUSCRIPT_MAP.md). Original plots in `model/figures` are development outputs. Use [publication](../publication/) for the November manuscript. The implementation uses position increment b; the manuscript uses normalized position s = 1 + b. Reference b = 1 means s = 2.

To repeat the original analysis in isolation, use the [November snapshot](https://github.com/murrayrudd/bitcoin-financialization-time-preference/tree/90dccd9a8251f52e186b5b79fe8cd47f1746a2da) and the instructions in that snapshot.
