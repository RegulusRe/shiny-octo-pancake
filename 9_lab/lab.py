"""Проста програма для запуску в GitHub Actions."""
import platform
import sys


def factorial(n: int) -> int:
    return 1 if n <= 1 else n * factorial(n - 1)


if __name__ == "__main__":
    name = sys.argv[1] if len(sys.argv) > 1 else "GitHub Actions"
    print(f"Привіт, {name}!")
    print(f"Python {platform.python_version()} на {platform.system()}")
    for i in range(1, 6):
        print(f"{i}! = {factorial(i)}")
