# Monte Carlo error scaling

How does the reported uncertainty change when you quadruple the number of histories? This Python utility checks a series of relative standard errors for a single tally. It reports a log–log slope and a per-run diagnostic that should stay approximately constant under inverse-square-root scaling.

## Quick start

Python 3.10+ and the standard library are sufficient. From the repository root run

```sh
python mc_error.py examples/synthetic.csv
python -m unittest -v
```

The example is synthetic. Increasing the history count from 100 to 400 reduces the relative standard error from 10% to 5%. The fitted slope is −0.5000 and the log-space R² is 1.0000 by construction.

## Using exported data

Create a UTF-8 CSV with the header `histories,relative_error`. Enter a positive integer history count and a positive finite fractional error per row. Enter 0.02 for 2%. Use at least three distinct counts. Each row has equal weight, including repeats.

For a Serpent study, export one consistently defined detector response and bin per series. Record how you calculated the active history count. Keep the model and sampling method fixed. The tool reads summary CSV files only.

## Interpretation

For independent histories with finite variance and a fixed nonzero mean, the standard error of the sample mean scales as 1/√N. The program fits log(error) = a + b log(N) by ordinary least squares and prints error × √N for each run. A systematic increase in that column merits checking correlations, changes in sampling or inconsistent normalization.

R² describes the log-space fit. A high value alone does not establish that b is close to −0.5. Constant errors give an undefined R². These diagnostics cannot establish physical accuracy, absence of bias or convergence of the underlying model.

## Provenance

Independent, AI-assisted implementation inspired by a statistical uncertainty exercise. All example values are synthetic. No institutional templates, original simulation decks, joint reports or measured results are distributed here.
