"""Small command-line calculator with reusable arithmetic operations."""

from __future__ import annotations


def calculate(choice: str, first: float, second: float) -> float:
    """Return the result for choices 1 (add), 2 (subtract), 3 (multiply), 4 (divide)."""
    operations = {
        "1": lambda: first + second,
        "2": lambda: first - second,
        "3": lambda: first * second,
        "4": lambda: first / second,
    }
    if choice not in operations:
        raise ValueError("Choose an operation from 1 to 4.")
    if choice == "4" and second == 0:
        raise ZeroDivisionError("Cannot divide by zero.")
    return operations[choice]()


def main() -> None:
    """Run the interactive calculator until the user chooses to exit."""
    print("Welcome to the Simple Calculator!")

    while True:
        print("\nSelect operation:")
        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")
        print("5. Exit")

        choice = input("Enter choice (1/2/3/4/5): ").strip()

        if choice == "5":
            print("Exiting the calculator. Goodbye!")
            return

        if choice not in {"1", "2", "3", "4"}:
            print("Invalid choice. Please select 1, 2, 3, 4 or 5.")
            continue

        try:
            first = float(input("Enter first number: "))
            second = float(input("Enter second number: "))
            result = calculate(choice, first, second)
        except ValueError:
            print("Please enter valid numbers.")
            continue
        except ZeroDivisionError as error:
            print(f"Error: {error}")
            continue

        symbols = {"1": "+", "2": "-", "3": "*", "4": "/"}
        print(f"{first} {symbols[choice]} {second} = {result}")


if __name__ == "__main__":
    main()
