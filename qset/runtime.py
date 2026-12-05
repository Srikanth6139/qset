"""QSET runtime module exported from master notebook."""

import math
import numpy as np


from .lexer_parser import parse_qset_source
from .compiler_qir import compile_to_qir
from .optimizer import cancel_adjacent_self_inverse
from .simulator import StatevectorEngine

def run_qset_program(source: str, num_qubits: int) -> dict:
    ops = cancel_adjacent_self_inverse(parse_qset_source(source))
    qir = compile_to_qir(ops, num_qubits)
    sim = StatevectorEngine(num_qubits)
    for gate, qubits in ops:
        if gate == "H":
            sim.apply_h(qubits[0])
        elif gate == "CX":
            sim.apply_cx(qubits[0], qubits[1])
    return {"qir": qir, "probabilities": sim.probabilities().tolist()}

