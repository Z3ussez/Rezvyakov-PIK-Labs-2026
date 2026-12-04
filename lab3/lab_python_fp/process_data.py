
import json
import sys
import random

from lab_python_fp.field import field
from lab_python_fp.unique import Unique
from lab_python_fp.print_result import print_result
from lab_python_fp.cm_timer import cm_timer_1


@print_result
def f1(arg):
    return sorted(
        Unique(field(arg, "job-name")),
        key=lambda x: (-len(x), x.lower())
    )


@print_result
def f2(arg):
    return list(filter(
        lambda x: x.lower().startswith(("программист", "разработчик")),
        arg
    ))


@print_result
def f3(arg):
    return list(map(
        lambda x: x + " с опытом Python",
        arg
    ))


@print_result
def f4(arg):
    random.seed(42)

    salaries = [
        random.randint(100000, 200000)
        for _ in range(len(arg))
    ]

    result = list(zip(arg, salaries))

    average = sum(salaries) // len(salaries) if salaries else 0

    result.append("Средняя зарплата: {} руб.".format(average))

    return result


if __name__ == "__main__":
    path = sys.argv[1]

    with open(path, encoding="utf-8") as file:
        data = json.load(file)

    with cm_timer_1():
        f4(f3(f2(f1(data))))
