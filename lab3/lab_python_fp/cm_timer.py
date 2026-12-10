
import time
from contextlib import contextmanager


class cm_timer_1:
    def __enter__(self):
        self.start = time.time()
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        elapsed = time.time() - self.start
        print("time: {}".format(round(elapsed, 2)))


@contextmanager
def cm_timer_2():
    start = time.time()

    try:
        yield
    finally:
        elapsed = time.time() - start
        print("time: {}".format(round(elapsed, 2)))


if __name__ == "__main__":
    with cm_timer_1():
        time.sleep(2)

    with cm_timer_2():
        time.sleep(2)
