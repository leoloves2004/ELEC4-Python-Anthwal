# Name: Leomhel P. Anthwal
# Section: IV-BSIT-C
# Activity: P6 - Recursion Toolkit
# Date: 2026-11-17
# Reference: Developed with ChatGPT assistance; review and explain before submitting.

from functools import lru_cache


# Base case: n == 0 returns 1. Recursive call: factorial(n - 1).
def factorial(n):
    if n < 0:
        raise ValueError("n cannot be negative.")
    if n == 0:
        return 1
    return n * factorial(n - 1)


# Base cases: F(0) = 0 and F(1) = 1. Calls: fibonacci(n - 1), fibonacci(n - 2).
@lru_cache(maxsize=None)
def fibonacci(n):
    # Cache results to avoid repeatedly computing the same recursive subproblems.
    if n < 0:
        raise ValueError("n cannot be negative.")
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


# Base case: n == 0 returns 0. Recursive call: sum_numbers(n - 1).
def sum_numbers(n):
    if n < 0:
        raise ValueError("n cannot be negative.")
    if n == 0:
        return 0
    return n + sum_numbers(n - 1)


# Base cases: empty list -> False; first item matches -> True.
# Recursive call: search(items[1:], target) searches the remaining items.
def search(items, target):
    if not items:
        return False
    if items[0] == target:
        return True
    return search(items[1:], target)


def read_integer():
    while True:
        try:
            value = int(input("Enter n (0 to 200): "))
            if not 0 <= value <= 200:
                raise ValueError
            return value
        except ValueError:
            print("Enter a whole number from 0 to 200 (keeps recursion within safe limits).")


def main():
    print("Leomhel P. Anthwal | IV-BSIT-C | P6 Recursion Toolkit")
    print("Fibonacci uses zero-based indexing: F(0)=0, F(1)=1.")
    while True:
        print("\n1. Factorial\n2. Fibonacci\n3. Sum 1 to n\n4. Recursive search\n5. Exit")
        choice = input("Choice: ").strip()
        if choice == "1":
            n = read_integer()
            print(f"{n}! = {factorial(n)}")
        elif choice == "2":
            n = read_integer()
            print(f"F({n}) = {fibonacci(n)}")
            # Loops are allowed in the menu, outside the four recursive functions.
            print(f"First {n} terms (F(0) through F({n - 1})): " if n else "First 0 terms: ",
                  [fibonacci(i) for i in range(n)], sep="")
        elif choice == "3":
            n = read_integer()
            print(f"Sum from 1 to {n} = {sum_numbers(n)}")
        elif choice == "4":
            items = input("Enter up to 200 items separated by commas: ").split(",")
            items = [item.strip() for item in items if item.strip()]
            if len(items) > 200:
                print("Too many items. Use at most 200.")
                continue
            target = input("Target (exact text, case-sensitive): ").strip()
            print(f"Found: {search(items, target)}")
        elif choice == "5":
            break
        else:
            print("Invalid choice. Select 1 to 5.")


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\nProgram closed.")
