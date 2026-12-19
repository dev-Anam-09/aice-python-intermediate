"""Demonstrates a guard clause and (result, error) tuple return pattern."""


def safe_divide(a: float, b: float) -> tuple[float | None, str | None]:
    """Divide `a` by `b`, returning `(result, None)` or `(None, error_message)`."""
    # Guard clause: exit early before performing division if the denominator is zero.
    if b == 0:
        return None, "Cannot divide by zero."

    result = a / b
    return result, None


def print_division_outcome(a: float, b: float) -> None:
    """Call safe_divide and print a clear summary of the result or error."""
    result, error = safe_divide(a, b)
    if error is not None:
        print(f"{a} / {b} -> Failed: {error}")
    else:
        print(f"{a} / {b} -> Success: {result}")


if __name__ == "__main__":
    # Valid case
    print_division_outcome(10, 2)

    # Invalid case (division by zero)
    print_division_outcome(10, 0)
