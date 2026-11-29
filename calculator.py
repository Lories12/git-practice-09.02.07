def add(a: float, b: float) -> float:
    """Возвращает сумму двух чисел."""
    return a + b


def multiply(a: float, b: float) -> float:
    """Возвращает произведение двух чисел."""
    return a * b


def divide(a: float, b: float) -> float:
    """Возвращает частное от деления a на b."""
    if b == 0:
        raise ValueError("Деление на ноль невозможно.")
    return a / b


if __name__ == "__main__":
    print(add(2, 3))       # Выведет: 5
    print(multiply(2, 3))  # Выведет: 6
    print(divide(6, 3))    # Выведет: 2.0

