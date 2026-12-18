import numpy as np


def solve(A):
    """Implement Matrix Transpose from the mathematical contract in README.md."""
    result = list(zip(*A))
    return np.array(result)
