import numpy as np
import math

def solve(a, b):
    """Implement Cosine Similarity from the mathematical contract in README.md."""
    norm_a = math.hypot(*a)
    norm_b = math.hypot(*b)
    if norm_a == 0 or norm_b == 0:
        cos = 0.0
    dot = dot = sum(x * y for x, y in zip(a, b))
    cos = dot / (math.hypot(* a) * math.hypot(* b))
    
    return cos
