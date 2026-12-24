import json
import sys
from pathlib import Path


if __package__:
    from .field import field
    from .get_random import gen_random
    from .unique import Unique
    from .print_result import print_result
    from .cm_timer import cm_timer_1
else:
    from field import field
    from get_random import gen_random
    from unique import Unique
    from print_result import print_result
    from cm_timer import cm_timer_1


@print_result
def f1(arg):
    return sorted(Unique(field(arg, "job-name"), ignore_case=True), key=str.casefold)


@print_result
def f2(arg):
    return list(filter(lambda job: job.casefold().startswith("программист"), arg))


@print_result
def f3(arg):
    return list(map(lambda job: f"{job} с опытом Python", arg))


@print_result
def f4(arg):
    salaries = gen_random(len(arg), 100000, 200000)
    return [f"{job}, зарплата {salary} руб." for job, salary in zip(arg, salaries)]


if __name__ == "__main__":
    if len(sys.argv) > 1:
        path = Path(sys.argv[1])
    else:
        path = Path(__file__).with_name("data_light.json")

    try:
        with path.open(encoding="utf-8-sig") as file:
            data = json.load(file)
    except FileNotFoundError:
        sys.exit(f"Файл не найден: {path}")
    except json.JSONDecodeError as error:
        sys.exit(f"Ошибка формата JSON: {error}")

    if not isinstance(data, list):
        sys.exit("Ошибка: JSON должен содержать список словарей.")

    if not all(isinstance(item, dict) for item in data):
        sys.exit("Ошибка: каждый элемент списка должен быть словарем.")

    if data and not any("job-name" in item for item in data):
        sys.exit(
            'Поле "job-name" не найдено. '
            "Проверь название поля профессии в JSON "
            "и укажи его в функции f1."
        )

    with cm_timer_1():
        f4(f3(f2(f1(data))))