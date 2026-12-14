import numpy as np

def leaky_relu(x: list | float, alpha: float = 0.01) -> np.ndarray:
    """
    Returns elementwise Leaky ReLU values as a NumPy array matching the input shape.
    """
    # Write code here
    x = np.asarray(x, dtype=np.float64)

    #f = np.where(condition, value if the condition is true, value if the condition is False)
    f = np.where(x>=0.0, x, alpha * x)

    return f