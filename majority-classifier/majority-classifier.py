import numpy as np

def majority_classifier(y_train: list, X_test: list) -> np.ndarray:
    """
    Returns a one-dimensional NumPy array.
    """
    # Write code here
    if len(X_test)==0:
        return np.asarray([])

    y_train = np.asarray(y_train)

    classes, idx, counts = np.unique(y_train, return_index=True, return_counts=True)

    mask = counts == counts.max()

    i = classes[mask][np.argmin(idx[mask])]

    maj = np.full((len(X_test),), i, dtype=int)
    
    return maj