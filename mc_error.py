"""Check the scaling of reported Monte Carlo relative standard errors."""
import argparse
import csv
import math
from pathlib import Path


def load_runs(stream):
    reader = csv.DictReader(stream)
    if reader.fieldnames != ["histories", "relative_error"]:
        raise ValueError("expected header histories,relative_error")
    runs = []
    for row in reader:
        try:
            n = int(row["histories"])
            error = float(row["relative_error"])
            if None in row or n <= 0 or error <= 0 or not math.isfinite(error):
                raise ValueError
        except (ValueError, TypeError) as exc:
            raise ValueError(f"invalid data on line {reader.line_num}") from exc
        runs.append((n, error))
    if len(set(n for n, _ in runs)) < 3:
        raise ValueError("provide at least three distinct history counts")
    return sorted(runs)


def fit(runs):
    """OLS slope and R squared of log(error) against log(histories)."""
    x, y = zip(*[(math.log(n), math.log(e)) for n, e in runs])
    mx, my = math.fsum(x) / len(x), math.fsum(y) / len(y)
    dx = [v - mx for v in x]
    dy = [v - my for v in y]
    xx = math.fsum(v*v for v in dx)
    yy = math.fsum(v*v for v in dy)
    if xx == 0:
        raise ValueError("history counts indistinguishable in log space")
    xy = math.fsum(a*b for a, b in zip(dx, dy))
    return xy / xx, xy*xy / (xx*yy) if len(set(y)) > 1 else None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_file", type=Path)
    args = parser.parse_args()
    try:
        with args.csv_file.open(encoding="utf-8-sig", newline="") as stream:
            runs = load_runs(stream)
        slope, score = fit(runs)
    except (OSError, ValueError, csv.Error) as exc:
        parser.error(str(exc))
    print(f"log-log slope = {slope:.4f} (reference -0.5000)")
    print("R² = undefined" if score is None else f"R² = {score:.4f}")
    print("histories,relative_error,error_times_sqrt_N")
    for n, error in runs:
        print(f"{n},{error:.6g},{error * math.sqrt(n):.6g}")


if __name__ == "__main__":
    main()
