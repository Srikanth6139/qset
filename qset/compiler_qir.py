"""QSET compiler_qir module exported from master notebook."""

import math
import numpy as np


def compile_to_qir(ops: list[tuple[str, list[int]]], num_qubits: int) -> dict:
    """Compile parsed operations into a QIR dictionary representation."""
    return {"qir_version": "3.0.0", "num_qubits": num_qubits, "instructions": ops}

