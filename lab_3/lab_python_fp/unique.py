class Unique:
    def __init__(self, items, **kwargs):
        self._items = iter(items)
        self._ignore_case = kwargs.get("ignore_case", False)
        self._seen = set()

    def __next__(self):
        for item in self._items:
            key = (
                item.casefold()
                if self._ignore_case and isinstance(item, str)
                else item
            )

            if key not in self._seen:
                self._seen.add(key)
                return item

        raise StopIteration

    def __iter__(self):
        return self


if __name__ == "__main__":
    numbers = [1, 1, 1, 2, 2, 2]
    letters = ["a", "A", "b", "B", "a", "A", "b", "B"]

    print(list(Unique(numbers)))
    print(list(Unique(letters)))
    print(list(Unique(letters, ignore_case=True)))
    print(list(Unique(x % 3 for x in range(10))))

    assert list(Unique(numbers)) == [1, 2]
    assert list(Unique(letters)) == ["a", "A", "b", "B"]
    assert list(Unique(letters, ignore_case=True)) == ["a", "b"]
    assert list(Unique(["Python", "PYTHON"], ignore_case=True)) == [
        "Python"
    ]
    assert list(Unique(x % 3 for x in range(10))) == [0, 1, 2]

    print("Тесты пройдены")