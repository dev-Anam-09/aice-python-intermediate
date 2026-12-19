"""Demonstrates local scope, global reads, and global mutation with `global`."""

app_name = "AiCE Scope Demo"

call_count = 0


def local_scope_demo() -> None:
    """Scenario 1: Local variable accessed inside its own function."""
       message = "Local variable inside local_scope_demo()"
    print(message)


def read_global_demo() -> None:
    """Scenario 2: Global variable read inside a function."""
        print(f"Reading global variable: {app_name}")


def increment_counter() -> int:
    """Scenario 3: Global variable modified inside a function using `global`."""
       global call_count
    call_count += 1
    print(f"call_count is now {call_count}")
    return call_count


if __name__ == "__main__":
    # Run Scenario 1 (local variable)
    local_scope_demo()

     read_global_demo()

       increment_counter()
    increment_counter()
    increment_counter()
