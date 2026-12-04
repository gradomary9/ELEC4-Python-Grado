# Mary Grado
# IV-BASIT C
# P6 - Recursion Toolkit
# December 4, 2026

from functools import cache


# Base case: 0! is 1. Recursive call: factorial(n - 1).
def factorial(n):
    if n < 0:
        raise ValueError("Factorial requires a nonnegative integer.")
    if n == 0:
        return 1
    return n * factorial(n - 1)


# Base cases: F(0) = 0 and F(1) = 1. Recursive calls: fibonacci(n - 1) and fibonacci(n - 2).
# Cache previously computed terms to avoid repeating the same calls.
@cache
def fibonacci(n):
    if n < 0:
        raise ValueError("Fibonacci requires a nonnegative index.")
    if n < 2:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


# Base case: the sum up to 0 is 0. Recursive call: sum_numbers(n - 1).
def sum_numbers(n):
    if n < 0:
        raise ValueError("The sum requires a nonnegative integer.")
    if n == 0:
        return 0
    return n + sum_numbers(n - 1)


# Base cases: an empty list returns False and a matching first item returns True.
# Recursive call: search(items[1:], target) checks the remaining items.
def search(items, target):
    if not items:
        return False
    if items[0] == target:
        return True
    return search(items[1:], target)


def read_number(prompt):
    while True:
        try:
            value = int(input(prompt))
        except ValueError:
            print("Enter a whole number of 0 or higher.")
            continue

        if value >= 0:
            return value
        print("Enter a whole number of 0 or higher.")


def main():
    while True:
        print("\nRecursion Toolkit | Mary Grado | IV-BASIT C")
        print("1. Factorial | 2. Fibonacci | 3. Sum | 4. Search | 5. Exit")
        choice = input("Choose an option: ").strip()

        try:
            if choice == "1":
                n = read_number("Enter n: ")
                print(f"Factorial of {n}: {factorial(n)}")
            elif choice == "2":
                n = read_number("Enter the Fibonacci index (starts at 0): ")
                print(f"Fibonacci F({n}): {fibonacci(n)}")
                terms = ", ".join(str(fibonacci(index)) for index in range(n))
                print(f"First {n} terms from F(0): {terms or '(none)'}")
            elif choice == "3":
                n = read_number("Enter n: ")
                print(f"Sum from 1 to {n}: {sum_numbers(n)}")
            elif choice == "4":
                values = input("Enter items separated by commas: ")
                items = [item.strip() for item in values.split(",") if item.strip()]
                target = input("Enter the item to search for: ").strip()
                print(f"Found: {search(items, target)}")
            elif choice == "5":
                print("Goodbye!")
                break
            else:
                print("Choose a number from 1 to 5.")
        except RecursionError:
            print("That input exceeds Python's recursion limit. Try a smaller input.")


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\nGoodbye!")
