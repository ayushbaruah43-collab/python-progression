"""Level 3: threading vs multiprocessing with concurrent.futures."""
import time
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
from threading import Lock, Thread


def io_task(n):
    time.sleep(0.1)  # simulates network/disk wait
    return n


def cpu_task(n):
    return sum(i * i for i in range(n))


class SafeCounter:
    def __init__(self):
        self.value = 0
        self._lock = Lock()

    def increment(self):
        with self._lock:
            self.value += 1


def main():
    start = time.perf_counter()
    with ThreadPoolExecutor(max_workers=8) as pool:
        print(list(pool.map(io_task, range(8))))
    print(f"threads (I/O-bound): {time.perf_counter() - start:.2f}s")

    counter = SafeCounter()
    threads = [Thread(target=lambda: [counter.increment() for _ in range(10_000)]) for _ in range(4)]
    [t.start() for t in threads]
    [t.join() for t in threads]
    print("counter:", counter.value)

    start = time.perf_counter()
    with ProcessPoolExecutor() as pool:
        results = list(pool.map(cpu_task, [2_000_000] * 4))
    print(f"processes (CPU-bound): {time.perf_counter() - start:.2f}s", results[0])


if __name__ == "__main__":  # required for multiprocessing on Windows/macOS
    main()
