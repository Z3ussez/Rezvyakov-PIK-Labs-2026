
class Unique:
    def __init__(self, items, **kwargs):
        self.items = iter(items)
        self.ignore_case = kwargs.get("ignore_case", False)
        self.seen = set()
        self.count = 0
        self.limit = 20

    def __iter__(self):
        return self

    def __next__(self):
        if self.count >= self.limit:
            raise StopIteration

        for item in self.items:
            key = item

            if self.ignore_case and isinstance(item, str):
                key = item.lower()

            if key not in self.seen:
                self.seen.add(key)
                self.count += 1
                return item

        raise StopIteration


if __name__ == "__main__":
    data = [1, 1, 2, 2, 3, 3, 4, 4, 5]

    unique = Unique(data)

    print(list(unique))
