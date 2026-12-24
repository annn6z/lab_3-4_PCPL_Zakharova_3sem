def field(items, *args):
    assert len(args) > 0, "Нужно указать хотя бы одно поле"

    for item in items:
        if len(args) == 1:
            value = item.get(args[0])

            if value is not None:
                yield value
        else:
            result = {}

            for key in args:
                value = item.get(key)

                if value is not None:
                    result[key] = value

            if result:
                yield result


if __name__ == "__main__":
    goods = [
        {"title": "Ковер", "price": 2000, "color": "green"},
        {"title": "Диван для отдыха", "color": "black"},
        {"title": None, "price": None},
        {"title": "Подарок", "price": 0},
    ]

    print("Одно поле:")
    print(list(field(goods, "title")))

    print("Несколько полей:")
    print(list(field(goods, "title", "price")))

    assert list(field(goods, "title")) == [
        "Ковер",
        "Диван для отдыха",
        "Подарок",
    ]

    assert list(field(goods, "price")) == [2000, 0]
    assert list(field([{}, {"title": None}], "title")) == []

    print("Все тесты пройдены")