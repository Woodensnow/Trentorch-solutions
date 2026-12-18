import numpy as np
import math

def solve(A) -> float:
    # TODO: Return the Frobenius norm of A.
    s1 = 0
    for row in A:
        norm = math.hypot(*row)
        s1 = math.hypot(norm,s1)
    return s1
