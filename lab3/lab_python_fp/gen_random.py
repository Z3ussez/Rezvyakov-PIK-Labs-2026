
import random


def gen_random(num_count, begin, end):
    even_numbers = list(range(begin, end + 1, 2))

    if begin % 2 != 0:
        even_numbers = list(range(begin + 1, end + 1, 2))

    if not even_numbers and num_count > 0:
        raise ValueError("В диапазоне нет четных чисел")

    for _ in range(num_count):
        yield random.choice(even_numbers)


if __name__ == "__main__":
    print(list(gen_random(10, 1, 10)))
