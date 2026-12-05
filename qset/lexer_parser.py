"""QSET lexer_parser module exported from master notebook."""

import math
import numpy as np


def parse_qset_source(source: str) -> list[tuple[str, list[int]]]:
    """Parse simple QSET gate instructions like 'H 0' or 'CX 0 1'."""
    ops = []
    for line in source.strip().splitlines():
        line = line.split("#", 1)[0].strip()
        if not line:
            continue
        parts = line.split()
        ops.append((parts[0].upper(), [int(q) for q in parts[1:]]))
    return ops

