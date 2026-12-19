"""Compares a pure discount calculator with an impure version using `global`."""

# Global state used only by the impure calculator to accumulate a running total.
running_total = 0.0


def calculate_discounted_price_pure(price: float, discount_percent: float) -> float:
    """Return the final price after discount with no side effects."""
    discount_factor = 1 - (discount_percent / 100)
    return price * discount_factor


def calculate_discounted_price_impure(price: float, discount_percent: float) -> float:
    """Return the final price and also add it to the global `running_total`."""
    global running_total
    final_price = price * (1 - (discount_percent / 100))
    running_total += final_price
    return final_price


if __name__ == "__main__":
    # Pure calls: deterministic outputs, no changes to `running_total`.
    p1 = calculate_discounted_price_pure(100.0, 10)
    p2 = calculate_discounted_price_pure(250.0, 20)
    p3 = calculate_discounted_price_pure(100.0, 10)
    print(f"Pure results: {p1:.2f}, {p2:.2f}, {p3:.2f} | running_total={running_total:.2f}")

    # Impure calls: same per-call formula, but `running_total` accumulates across calls.
    i1 = calculate_discounted_price_impure(100.0, 10)
    i2 = calculate_discounted_price_impure(250.0, 20)
    i3 = calculate_discounted_price_impure(100.0, 10)
    print(f"Impure results: {i1:.2f}, {i2:.2f}, {i3:.2f} | running_total={running_total:.2f}")

    # Observed behavioural difference:
    # The pure function is referentially transparent and isolated—calling it
    # repeatedly with (100.0, 10) always returns 90.00 and leaves external state
    # untouched, making it safe to replay, cache, or unit-test in any order.
    # The impure function introduces temporal coupling via `running_total`: even
    # though each call still returns the discounted item price, re-running the
    # script or changing call order/count changes global state (here reaching
    # 380.00), which can cause subtle bugs in tests or concurrent code.
