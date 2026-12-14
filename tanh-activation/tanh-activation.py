import numpy as np

def tanh(x: list) -> np.ndarray:
    """
    Returns a NumPy array with the same shape as x.
    """
    # Write code here
    x = np.asarray(x, dtype=np.float64)

    num = np.exp(x) - np.exp(-x)
    den = np.exp(x) + np.exp(-x)

    t = num/den

    return t