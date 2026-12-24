from random import randint


def gen_random(num_count, begin, end):
    for _ in range(num_count):
        yield randint(begin, end)


if __name__ == "__main__":
    result = list(gen_random(5, 1, 3))

    print("Случайные числа:")
    print(result)

    assert len(result) == 5
    assert all(1 <= number <= 3 for number in result)
    assert list(gen_random(3, 7, 7)) == [7, 7, 7]
    assert list(gen_random(0, 1, 3)) == []

    print("Все тесты пройдены")