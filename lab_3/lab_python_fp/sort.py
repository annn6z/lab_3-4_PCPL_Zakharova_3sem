data = [4, -30, 30, 100, -100, 123, 1, 0, -1, -4]


if __name__ == "__main__":
    # Без lambda: сортировка и вывод одной строкой.
    print(sorted(data, key=abs, reverse=True))

    # С lambda: сортировка и вывод одной строкой.
    print(sorted(data, key=lambda value: abs(value), reverse=True))