"""Level 3: concurrent I/O with asyncio."""
import asyncio
import random
import time


async def fetch(name: str, delay: float) -> str:
    await asyncio.sleep(delay)
    return f"{name} done after {delay:.1f}s"


async def worker(name: str, queue: asyncio.Queue, results: list):
    while True:
        job = await queue.get()
        await asyncio.sleep(0.05)
        results.append((name, job * job))
        queue.task_done()


async def main():
    start = time.perf_counter()
    results = await asyncio.gather(fetch("A", 0.3), fetch("B", 0.2), fetch("C", 0.1))
    print(results)
    print(f"concurrent total: {time.perf_counter() - start:.2f}s (not 0.6s)")

    # Timeouts
    try:
        await asyncio.wait_for(fetch("slow", 2), timeout=0.2)
    except asyncio.TimeoutError:
        print("timed out as expected")

    # Producer / consumer with a queue and semaphore-like worker pool
    queue: asyncio.Queue = asyncio.Queue()
    out: list = []
    workers = [asyncio.create_task(worker(f"w{i}", queue, out)) for i in range(3)]
    for n in range(1, 10):
        queue.put_nowait(n)
    await queue.join()
    for w in workers:
        w.cancel()
    print(sorted(r[1] for r in out))


if __name__ == "__main__":
    asyncio.run(main())
