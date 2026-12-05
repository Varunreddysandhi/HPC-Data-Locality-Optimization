"""Compare memory layouts for column-wise summation."""
import csv
import platform
import statistics
import time
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


def column_sum(matrix):
    """Use identical operations for both memory layouts."""
    total = 0.0
    for column in range(matrix.shape[1]):
        total += matrix[:, column].sum()
    return total


def benchmark(size, trials=7):
    """Time summation only, excluding allocation and conversion."""
    baseline = np.ones((size, size), dtype=np.float64, order="C")
    optimized = np.asfortranarray(baseline)
    assert baseline.flags.c_contiguous
    assert optimized.flags.f_contiguous
    assert np.array_equal(baseline, optimized)
    expected = float(size * size)
    samples = [[], []]
    matrices = [baseline, optimized]
    for matrix in matrices:
        assert column_sum(matrix) == expected
    for trial in range(trials):
        for i in ([0, 1] if trial % 2 == 0 else [1, 0]):
            start = time.perf_counter()
            result = column_sum(matrices[i])
            elapsed = time.perf_counter() - start
            assert result == expected
            samples[i].append(elapsed)
    base, opt = map(statistics.median, samples)
    row = {"size": size, "baseline_seconds": base,
           "optimized_seconds": opt, "speedup": base / opt,
           "reduction_percent": 100 * (1 - opt / base)}
    print(f"\nMatrix: {size} x {size}")
    print(f"Baseline strides: {baseline.strides}; optimized: {optimized.strides}")
    print(f"Baseline: {base:.6f} s | Optimized: {opt:.6f} s")
    print(f"Speedup: {row['speedup']:.2f}x | Reduction: {row['reduction_percent']:.2f}%")
    print("Correctness: PASSED")
    return row


def main():
    print("HPC DATA LOCALITY OPTIMIZATION")
    print(f"Python {platform.python_version()} | NumPy {np.__version__} | {platform.machine()}")
    rows = [benchmark(size) for size in (1024, 2048, 4096)]
    output = Path(__file__).resolve().parent / "results"
    output.mkdir(exist_ok=True)
    with (output / "benchmark.csv").open("w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    positions = np.arange(len(rows))
    fig, ax = plt.subplots(figsize=(8, 4.8))
    ax.bar(positions - .18, [r["baseline_seconds"] * 1000 for r in rows], .36, label="Row-major")
    ax.bar(positions + .18, [r["optimized_seconds"] * 1000 for r in rows], .36, label="Column-major")
    ax.set_xticks(positions, [f"{r['size']} x {r['size']}" for r in rows])
    ax.set_ylabel("Median execution time (ms)")
    ax.set_title("Column-wise summation: memory layout comparison")
    ax.legend()
    fig.tight_layout()
    fig.savefig(output / "performance.png", dpi=200)
    plt.close(fig)
    print("\nSaved benchmark.csv and performance.png in results/")


if __name__ == "__main__":
    main()
