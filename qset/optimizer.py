"""QSET optimizer module exported from master notebook."""

import math
import numpy as np


def cancel_adjacent_self_inverse(ops: list[tuple[str, list[int]]]) -> list[tuple[str, list[int]]]:
    """Cancel back-to-back identical H, X, or CX gates on the same qubits."""
    optimized = []
    for op in ops:
        if optimized and optimized[-1] == op and op[0] in {"H", "X", "Z", "CX"}:
            optimized.pop()
        else:
            optimized.append(op)
    return optimized

