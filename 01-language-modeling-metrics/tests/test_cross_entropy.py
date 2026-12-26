from src.cross_entropy import calculate_cross_entropy
import pytest

def test_cross_entropy():
    with pytest.raises(ValueError):
        calculate_cross_entropy([])



def test_cross_entropy_invalid_probabilities():
    with pytest.raises(ValueError):
        calculate_cross_entropy([0.5, -0.5])

    with pytest.raises(ValueError):
        calculate_cross_entropy([0.5, 1.5])

    with pytest.raises(ValueError):
        calculate_cross_entropy([0.5, 0.6])  # Sum is not 1