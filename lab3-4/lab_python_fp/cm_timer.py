import time
from contextlib import contextmanager


class cm_timer_1:
    def __enter__(self):
        self._start = time.perf_counter()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        elapsed = time.perf_counter() - self._start
        print(f"time: {elapsed:.2f}")
        return False


@contextmanager
def cm_timer_2():
    start = time.perf_counter()
    try:
        yield
    finally:
        elapsed = time.perf_counter() - start
        print(f"time: {elapsed:.2f}")


if __name__ == '__main__':
    print("Замер через cm_timer_1 (класс):")
    with cm_timer_1():
        time.sleep(1.5)

    print("Замер через cm_timer_2 (contextlib):")
    with cm_timer_2():
        time.sleep(1.5)
