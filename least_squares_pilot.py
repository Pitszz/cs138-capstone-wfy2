from __future__ import annotations

from math import sqrt
import numpy as np


def create_matrix(data: np.ndarray | list[list[float]]) -> np.ndarray:
    """Create the standardized design matrix [1, z_1, ..., z_p] for least squares."""
    data_rows = len(data)
    assert data_rows > 0
    cols = len(data[0])
    matrix = np.ones((data_rows, cols + 1), dtype=float)

    for j in range(1, cols + 1):
        col_idx = j - 1
        mean = sum(float(data[k][col_idx]) for k in range(data_rows)) / data_rows
        sd = sqrt(sum((float(data[k][col_idx]) - mean) ** 2 for k in range(data_rows)) / data_rows)
        if sd == 0.0:
            raise ValueError(f"Predictor column {col_idx} has zero variance.")
        for i in range(data_rows):
            matrix[i, j] = (float(data[i][col_idx]) - mean) / sd

    return matrix


def solve_matrix_qr(coefficients: np.ndarray, results: np.ndarray) -> np.ndarray:
    """Solve least squares A * x ≈ b using reduced QR factorization."""
    Q, R = np.linalg.qr(coefficients, mode="reduced")
    y = Q.T @ results
    x = np.linalg.solve(R, y)
    return x


def get_largest_factor(results: np.ndarray) -> np.ndarray:
    """Return 1-based index/indices of the factor(s) with largest |beta|."""
    max_abs = -1.0
    ind: list[int] = []
    for i in range(len(results)):
        val = abs(float(results[i]))
        if val > max_abs:
            max_abs = val
            ind = [i + 1]
        elif val == max_abs:
            ind.append(i + 1)

    return np.array(ind, dtype=int)