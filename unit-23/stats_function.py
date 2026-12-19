"""Demonstrates returning multiple values from a function and tuple unpacking."""


def analyse(numbers: list[float]) -> tuple[float, float, float]:
    """Return the minimum, maximum, and average of a non-empty list of numbers."""
    if not numbers:
        raise ValueError("Cannot analyse an empty list of numbers.")

    minimum = min(numbers)
    maximum = max(numbers)
    average = sum(numbers) / len(numbers)
    return minimum, maximum, average


if __name__ == "__main__":
    sample_numbers = [12, 4, 28, 19, 7]

    # Call analyse once and unpack all three returned values into separate variables.
    minimum_val, maximum_val, average_val = analyse(sample_numbers)

    print(f"Numbers: {sample_numbers}")
    print(f"Minimum: {minimum_val}")
    print(f"Maximum: {maximum_val}")
    print(f"Average: {average_val:.2f}")
