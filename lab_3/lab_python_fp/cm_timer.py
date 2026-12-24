from contextlib import contextmanager
from time import perf_counter, sleep


class cm_timer_1:
    def __enter__(self):
        self._start = perf_counter()
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        elapsed = perf_counter() - self._start
        print(f"time: {elapsed:.3f}")

        # Не подавляем исключения внутри блока with.
        return False


@contextmanager
def cm_timer_2():
    start = perf_counter()

    try:
        yield
    finally:
        elapsed = perf_counter() - start
        print(f"time: {elapsed:.3f}")


if __name__ == "__main__":
    print("Таймер на основе класса:")
    with cm_timer_1():
        sleep(0.5)

    print("Таймер с использованием contextlib:")
    with cm_timer_2():
        sleep(0.5)