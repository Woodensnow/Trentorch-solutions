import numpy as np
import math

def solve(x):
    """Implement Normalize a Vector from the mathematical contract in README.md."""
    final_x = []
    norm = math.hypot(*x)
    if norm == 0:
        raise ValueError("Not supported")
    for v in x:
        unit = v / norm
        final_x.append(unit) 
    
    return final_x
