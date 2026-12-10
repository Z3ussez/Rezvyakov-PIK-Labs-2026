
class Unique:
    def __init__(self, items, *, N=None, **kwargs):
        """Возвращает уникальные элементы, при заданном N — не более N."""
        self.items = iter(items)
        self.ignore_case = kwargs.get("ignore_case", False)
        self.seen = set()
        self.limit = N

    def __iter__(self):
        return self

    def __next__(self):
        if self.limit is not None and len(self.seen) >= self.limit:
            raise StopIteration

        for item in self.items:
            key = item

            if self.ignore_case and isinstance(item, str):
                key = item.lower()

            if key not in self.seen:
                self.seen.add(key)
                return item

        raise StopIteration


if __name__ == "__main__":
    data = [1, 1, 2, 2, 3, 3, 4, 4, 5]
    print(list(Unique(data, N=3)))
