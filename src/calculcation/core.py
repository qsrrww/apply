"""Core calculation helpers."""

from typing import Iterable, TypeVar


T = TypeVar("T")


def _require_values(values: Iterable[T], name: str) -> list[T]:
    result = list(values)
    if not result:
        raise ValueError(f"{name} requires at least one value")
    return result


def add(*values: float) -> float:
    """Return the sum of the supplied values."""
    result = 0
    for value in _require_values(values, "add"):
        result += value
    return result


def subtract(first: float, *rest: float) -> float:
    """Subtract the rest of the values from the first value."""
    if not rest:
        return first
    result = first
    for value in rest:
        result -= value
    return result


def multiply(*values: float) -> float:
    """Return the product of the supplied values."""
    result = 1
    for value in _require_values(values, "multiply"):
        result *= value
    return result


def divide(numerator: float, denominator: float) -> float:
    """Divide numerator by denominator."""
    if denominator == 0:
        raise ZeroDivisionError("denominator cannot be zero")
    return numerator / denominator


def average(*values: float) -> float:
    """Return the arithmetic mean of the supplied values."""
    items = _require_values(values, "average")
    return sum(items) / len(items)


def percentage(value: float, total: float) -> float:
    """Return value as a percentage of total."""
    if total == 0:
        raise ZeroDivisionError("total cannot be zero")
    return value / total * 100


def clamp(value: float, minimum: float, maximum: float) -> float:
    """Restrict value to the inclusive range from minimum to maximum."""
    if minimum > maximum:
        raise ValueError("minimum cannot be greater than maximum")
    return max(minimum, min(value, maximum))
