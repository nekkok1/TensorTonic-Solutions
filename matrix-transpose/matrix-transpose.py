import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transposed matrix as a NumPy array.
    """
    # Write code here
    A = np.array(A, dtype=np.float64)

    B = np.zeros((A.shape[1], A.shape[0]), dtype=np.float64)
    i = np.arange(A.shape[0])
    j = np.arange(A.shape[1])

    B[j,i[:, None]] = A[i[:, None],j]
    
    return B