import numpy as np
from numpy.typing import ArrayLike


def solve(x: ArrayLike) -> np.ndarray:
    """
    Convert a one-dimensional vector of logits into probabilities with the softmax function,
    computed stably by subtracting the maximum first.

    Returns:
        A float NumPy vector of the same length whose entries are positive and sum to 1.
    """
    x_max = np.max(x, axis=-1, keepdims=True)
    shifted_x = x - x_max

    exp_x = np.exp(shifted_x)

    total_exp_x = np.sum(exp_x, axis=-1, keepdims=True)

    return exp_x / total_exp_x
