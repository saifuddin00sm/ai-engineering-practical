import numpy as np


def calculate_cross_entropy(probabilities):

    if len(probabilities) == 0:
        raise ValueError("probabilities must not be empty")


    if not isinstance(probabilities, (list, tuple)):
        raise TypeError(
            f"probabilities must be a list or tuple, got {type(probabilities).__name__}"
        )

    if not all(0 <= p <= 1 for p in probabilities):
        raise ValueError("All probabilities must be between 0 and 1, inclusive.")

    cross_entropy = 0.0
    for p in probabilities:
        cross_entropy += p * (np.log(p))

    return -cross_entropy


# Example usage:
probabilities = [0.1, 0.2, 0.3, 0.4]
try:
    cross_entropy_value = calculate_cross_entropy(probabilities)
    print(f"Cross-entropy: {cross_entropy_value}")
except ValueError as e:
    print(e)
