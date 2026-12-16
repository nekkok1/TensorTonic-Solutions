import numpy as np

def entropy_node(y: list[int]) -> float:
    """
    Returns the Shannon entropy as a Python float.
    """
    # Write code here
    y = np.asarray(y, dtype=np.float64)

    counts, classes = np.unique(y, return_counts=True)

    probs = classes / len(y)

    mask = probs != 0

    H = -np.sum(probs[mask] * np.log2(probs[mask]))
    
    return float(H)