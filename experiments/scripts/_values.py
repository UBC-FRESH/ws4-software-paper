"""Typed access to values read from CSV rows and JSON payloads.

The experiment scripts read rows as ``dict[str, object]`` and JSON events as
``dict[str, object]``. These helpers narrow a value before it is used as a number, so a malformed
input raises a clear error instead of a type error deep in an aggregation.
"""

from __future__ import annotations


def as_float(value: object, field: str = "value") -> float:
    """Return a float from a row or payload value.

    Parameters
    ----------
    value : object
        The candidate value.
    field : str, optional
        Field name for the error (default ``value``).

    Returns
    -------
    float
        The value.

    Raises
    ------
    TypeError
        When the value is not a number or a numeric string.
    """
    if isinstance(value, bool):
        raise TypeError(f"{field} must be a number")
    if isinstance(value, (int, float)):
        return float(value)
    if isinstance(value, str):
        try:
            return float(value)
        except ValueError as error:
            raise TypeError(f"{field} must be a number") from error
    raise TypeError(f"{field} must be a number")


def as_int(value: object, field: str = "value") -> int:
    """Return an integer from a row or payload value.

    Parameters
    ----------
    value : object
        The candidate value.
    field : str, optional
        Field name for the error (default ``value``).

    Returns
    -------
    int
        The value.

    Raises
    ------
    TypeError
        When the value is not an integer or an integer string.
    """
    if isinstance(value, bool):
        raise TypeError(f"{field} must be an integer")
    if isinstance(value, int):
        return value
    if isinstance(value, str):
        try:
            return int(value)
        except ValueError as error:
            raise TypeError(f"{field} must be an integer") from error
    if isinstance(value, float) and value.is_integer():
        return int(value)
    raise TypeError(f"{field} must be an integer")


def as_int_list(value: object, field: str = "value") -> list[int]:
    """Return a list of integers from a row or payload value.

    Parameters
    ----------
    value : object
        The candidate value.
    field : str, optional
        Field name for the error (default ``value``).

    Returns
    -------
    list of int
        The values, or an empty list when the value is not a sequence.

    Raises
    ------
    TypeError
        When the value is a sequence that holds a non-integer.
    """
    if value is None:
        return []
    if not isinstance(value, (list, tuple)):
        return []
    return [as_int(item, field) for item in value]
