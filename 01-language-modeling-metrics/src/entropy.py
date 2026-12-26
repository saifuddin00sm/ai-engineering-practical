import math
from collections.abc import Sequence
from numbers import Real

# How far the probabilities may sum from 1 and still count as a distribution.
# Floating-point sums like 0.1 + 0.2 + 0.7 rarely land exactly on 1.0.
DEFAULT_TOLERANCE = 1e-6


def calculate_entropy(
    probabilities: Sequence[float],
    base: float = 2,
    tolerance: float = DEFAULT_TOLERANCE,
) -> float:
    """Return the Shannon entropy H(p) = -sum(p * log(p)) of a distribution.

    Args:
        probabilities: The probability of each outcome. A list or tuple of
            real numbers, each in [0, 1], summing to 1 within ``tolerance``.
        base: Logarithm base. 2 gives bits (default), math.e gives nats.
        tolerance: Allowed absolute difference between the sum and 1.

    Returns:
        The entropy, in units set by ``base``. Always >= 0.

    Raises:
        TypeError: If ``probabilities`` is not a list or tuple, or holds a
            value that is not a real number.
        ValueError: If the distribution is empty, holds NaN, infinity or a
            negative value, or does not sum to 1; or if ``base`` or
            ``tolerance`` is invalid.

    Zero probabilities contribute nothing: by convention 0 * log(0) = 0,
    which is the limit of p * log(p) as p -> 0.
    """
    _validate_options(base, tolerance)
    _validate_distribution(probabilities, tolerance)

    entropy = -sum(p * math.log(p, base) for p in probabilities if p > 0)

    # A distribution with one certain outcome gives -0.0; report it as 0.0.
    return entropy + 0.0


def _validate_options(base: float, tolerance: float) -> None:
    if isinstance(base, bool) or not isinstance(base, Real):
        raise TypeError(f"base must be a real number, got {type(base).__name__}")
    if not math.isfinite(base) or base <= 0 or base == 1:
        raise ValueError(f"base must be positive, finite and not 1, got {base}")

    if isinstance(tolerance, bool) or not isinstance(tolerance, Real):
        raise TypeError(
            f"tolerance must be a real number, got {type(tolerance).__name__}"
        )
    if not math.isfinite(tolerance) or tolerance < 0:
        raise ValueError(f"tolerance must be non-negative and finite, got {tolerance}")


def _validate_distribution(probabilities: Sequence[float], tolerance: float) -> None:
    if not isinstance(probabilities, (list, tuple)):
        raise TypeError(
            "probabilities must be a list or tuple, "
            f"got {type(probabilities).__name__}"
        )
    if len(probabilities) == 0:
        raise ValueError("probabilities must not be empty")

    for i, p in enumerate(probabilities):
        # bool is a subclass of int, so True would otherwise pass as 1.
        if isinstance(p, bool) or not isinstance(p, Real):
            raise TypeError(
                f"probabilities[{i}] must be a real number, got {type(p).__name__}"
            )
        if not math.isfinite(p):
            raise ValueError(f"probabilities[{i}] must be finite, got {p}")
        if p < 0:
            raise ValueError(f"probabilities[{i}] must be non-negative, got {p}")

    # math.fsum avoids the rounding error that builds up in a plain sum.
    total = math.fsum(probabilities)
    if not math.isclose(total, 1.0, rel_tol=0.0, abs_tol=tolerance):
        raise ValueError(
            f"probabilities must sum to 1 (within {tolerance}), got {total}"
        )


if __name__ == "__main__":
    prediction_a = [0.90, 0.07, 0.03]

    # prediction_b = [0.25, 0.25, 0.25, 0.25]
    prediction_b =  [0.125] * 8
    prediction_c = [1.0, 0.0, 0.0]

    prediction_d = [0.5, 0.5]



    print('Prediction A:', calculate_entropy(prediction_a))
    print('Prediction B:', calculate_entropy(prediction_b))
    print('Prediction C:', calculate_entropy(prediction_c))
    print('Prediction D:', calculate_entropy(prediction_d))


# ****Outputs******
# Prediction A: 0.5571246835123504
# Prediction B: 3.0
# Prediction C: 0.0
# Prediction D: 1.0