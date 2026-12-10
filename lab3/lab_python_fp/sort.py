
data = [4, -30, 30, 100, -100, 123, 1, 0, -1, -4]


def absolute_value(x):
    return abs(x)


if __name__ == "__main__":
    # Без lambda
    result = sorted(data, key=absolute_value, reverse=True)
    print(result)

    # С lambda
    result_with_lambda = sorted(
        data,
        key=lambda x: abs(x),
        reverse=True
    )
    print(result_with_lambda)
