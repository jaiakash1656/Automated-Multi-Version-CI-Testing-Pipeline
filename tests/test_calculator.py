"""Unit tests for the calculator module."""

import pytest

from app.calculator import add, divide, is_prime


def test_add() -> None:
    """Verify addition with positive, negative, and zero inputs."""
    assert add(2, 3) == 6
    assert add(-1, 1) == 0
    assert add(0, 0) == 0


def test_divide() -> None:
    """Verify division returns expected quotient."""
    assert divide(10, 2) == 5.0
    assert divide(7, 2) == 3.5


def test_divide_by_zero() -> None:
    """Verify dividing by zero raises ZeroDivisionError."""
    with pytest.raises(ZeroDivisionError, match="Cannot divide by zero"):
        divide(5, 0)


@pytest.mark.parametrize(
    ("value", "expected"),
    [
        (1, False),
        (2, True),
        (9, False),
        (13, True),
    ],
)
def test_is_prime(value: int, expected: bool) -> None:
    """Verify primality checks for boundary, prime, and composite numbers."""
    assert is_prime(value) is expected
