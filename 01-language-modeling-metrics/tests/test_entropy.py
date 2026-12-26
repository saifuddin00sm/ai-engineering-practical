from src.entropy import calculate_entropy, _validate_distribution, _validate_options
import pytest

def test_entropy():
    assert calculate_entropy([1.0]) == 0.0
    assert calculate_entropy([0.25, 0.25, 0.25, 0.25], base=2) == 2.0


def test_entropy_validate_distribution():
    with pytest.raises(TypeError):
        _validate_distribution("Not a list or tuple", 1e-6)

    with pytest.raises(ValueError, match="probabilities must not be empty"):
        _validate_distribution([], 1e-6)

    with pytest.raises(ValueError):
        _validate_distribution([0.50, 0.75, 0.25], 1e-6)


def test_validate_negative_probability():
    with pytest.raises(ValueError, match="probabilities\\[1\\] must be non-negative"):
        _validate_distribution([0.5, -0.5], 1e-6)


def test_entropy_options():
    with pytest.raises(ValueError):
        _validate_options(0.0, 1e-6)

    with pytest.raises(ValueError):
        _validate_options(2.0, -1e-6)
    with pytest.raises(ValueError):
        _validate_options(-2.0, float('inf'))