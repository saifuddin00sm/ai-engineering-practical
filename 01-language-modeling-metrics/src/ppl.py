import math

def calculate_perplexity(probabilities):
    # Validate the probabilities list
    if not all(0 <= p <= 1 for p in probabilities):
        raise ValueError("All probabilities must be between 0 and 1.")
    if not math.isclose(sum(probabilities), 1, rel_tol=1e-9):
        raise ValueError("The sum of probabilities must be exactly 1.")

    # Calculate the perplexity
    perplexity = math.exp(-sum(p * math.log2(p) for p in probabilities))

    return perplexity

# Example usage:
probabilities = [0.80, 0.15, 0.05]
try:
    perplexity = calculate_perplexity(probabilities)
    print(f"Perplexity: {perplexity}")
except ValueError as e:
    print(e)