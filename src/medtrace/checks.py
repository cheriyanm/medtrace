"""Simple checks for medication records."""


def is_valid_quantity(quantity: int) -> bool:
    """Return True if the quantity is between 1 and 500."""
    return 1 <= quantity <= 500
