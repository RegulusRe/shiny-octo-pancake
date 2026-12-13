"""Перевірка даних, функції для юніт-тестів та функція з input()."""

VOWELS = "аеєиіїоуюяaeiouy"


def check_number(value: str) -> int:
    """Перетворює рядок у ціле число від 1 до 100, інакше кидає ValueError."""
    if not value.strip().lstrip("-").isdigit():
        raise ValueError("Потрібно ввести ціле число")
    number = int(value)
    assert 1 <= number <= 100, "Число має бути від 1 до 100!"
    return number


def count_symbols(text: str) -> int:
    return len(text)


def divide(a: float, b: float) -> float:
    return a / b


def count_vowels(text: str) -> int:
    """Рахує голосні літери (українські та англійські) без урахування регістру."""
    return sum(1 for ch in text.lower() if ch in VOWELS)


def ask_age() -> int:
    """Запитує вік у користувача та повертає його як число."""
    age = int(input("Введіть ваш вік: "))
    if age < 0:
        raise ValueError("Вік не може бути від'ємним")
    return age


if __name__ == "__main__":
    for raw in ["42", "0", "abc"]:
        try:
            print(f"{raw!r} -> {check_number(raw)}")
        except (ValueError, AssertionError) as error:
            print(f"{raw!r} -> помилка: {error}")
