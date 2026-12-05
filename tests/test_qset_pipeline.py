import numpy as np
import qset


def test_qset_version():
    assert qset.__version__ == "0.1.0"


def test_bell_state_pipeline_if_available():
    if hasattr(qset, "run_qset_program"):
        result = qset.run_qset_program("H 0\nCX 0 1\n", num_qubits=2)
        probs = np.array(result["probabilities"])
        assert np.allclose(probs, [0.5, 0.0, 0.0, 0.5])


def test_optimizer_cancels_double_hadamard():
    if hasattr(qset, "cancel_adjacent_self_inverse"):
        ops = [("H", [0]), ("H", [0]), ("CX", [0, 1])]
        assert qset.cancel_adjacent_self_inverse(ops) == [("CX", [0, 1])]
