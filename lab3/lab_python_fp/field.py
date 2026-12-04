
def field(items, *args):
    assert len(args) > 0

    for item in items:
        if len(args) == 1:
            value = item.get(args[0])
            if value is not None:
                yield value
        else:
            result = {
                key: item[key]
                for key in args
                if item.get(key) is not None
            }

            if result:
                yield result


if __name__ == "__main__":
    people = [
        {
            "full_name": "Иванов Иван Иванович",
            "age": 20,
            "gender": "Мужской"
        },
        {
            "full_name": "Петров Петр Петрович",
            "age": 45,
            "gender": "Мужской"
        },
        {
            "full_name": "Анна Иванова",
            "age": None,
            "gender": "Женский"
        }
    ]

    print(list(field(people, "full_name")))
    print(list(field(people, "full_name", "age")))
