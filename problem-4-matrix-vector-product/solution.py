import numpy as np
import math

def solve(A, x):
    """Implement Matrix-Vector Product from the mathematical contract in README.md."""
    result = []

    for row in A:
        dot =sum(a * b for a,b in zip(row,x))
        result.append(dot)
    if any(len(x) != len(row) for row in A):
        raise ValueError("Not Supported data")
    return np.array(result)
