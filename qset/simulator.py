"""QSET simulator module exported from master notebook."""

import math
import numpy as np


class StatevectorEngine:
    """Minimal deterministic statevector simulator for QSET circuits."""
    def __init__(self, num_qubits: int):
        self.num_qubits = num_qubits
        self.state = np.zeros(1 << num_qubits, dtype=complex)
        self.state[0] = 1.0 + 0.0j

    def apply_h(self, target: int) -> None:
        inv_sqrt2 = 1.0 / math.sqrt(2.0)
        new_state = self.state.copy()
        for i in range(len(self.state)):
            if not (i & (1 << target)):
                j = i | (1 << target)
                a, b = self.state[i], self.state[j]
                new_state[i] = (a + b) * inv_sqrt2
                new_state[j] = (a - b) * inv_sqrt2
        self.state = new_state

    def apply_cx(self, control: int, target: int) -> None:
        new_state = self.state.copy()
        for i in range(len(self.state)):
            if (i & (1 << control)) and not (i & (1 << target)):
                j = i | (1 << target)
                new_state[i], new_state[j] = self.state[j], self.state[i]
        self.state = new_state

    def probabilities(self) -> np.ndarray:
        return np.abs(self.state) ** 2

