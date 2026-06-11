from time import perf_counter
from threading import Thread
from multiprocessing import Process, Queue

LOW = 2
HIGH = 1_000_000
K = 4

def is_prime(n: int) -> bool:
    if n <= 1:
        return False
    if n <= 3:
        return True
    if n % 2 == 0 or n % 3 == 0:
        return n in (2, 3)
    i = 5
    while i * i <= n:
        if n % i == 0 or n % (i + 2) == 0:
            return False
        i += 6
    return True

def split_range(low, high, k):
    total = high - low + 1
    base = total // k
    ranges = []
    start = low
    for i in range(k):
        end = start + base - 1
        if i == k - 1:
            end = high
        ranges.append((start, end))
        start = end + 1
    return ranges

def count_primes_range(a, b):
    return sum(1 for n in range(a, b + 1) if is_prime(n))

def proc_worker(a, b, q):
    q.put(count_primes_range(a, b))

def thread_worker(idx, a, b, results):
    results[idx] = count_primes_range(a, b)

def main():
    ranges = split_range(LOW, HIGH, K)

    # последовательный
    t0 = perf_counter()
    seq_count = sum(count_primes_range(a, b) for a, b in ranges)
    seq_time = perf_counter() - t0

    # многопоточный
    results = [0] * K
    threads = []
    t0 = perf_counter()
    for idx, (a, b) in enumerate(ranges):
        th = Thread(target=thread_worker, args=(idx, a, b, results))
        threads.append(th)
        th.start()
    for th in threads:
        th.join()
    thr_count = sum(results)
    thr_time = perf_counter() - t0

    # многопроцессный
    q = Queue()
    procs = []
    t0 = perf_counter()
    for a, b in ranges:
        p = Process(target=proc_worker, args=(a, b, q))
        procs.append(p)
        p.start()
    proc_count = sum(q.get() for _ in procs)
    for p in procs:
        p.join()
    proc_time = perf_counter() - t0

    assert seq_count == thr_count == proc_count
    print(f"Количество простых: {seq_count}")
    print("Время (сек):")
    print(f"  Последовательный : {seq_time:.4f}")
    print(f"  Многопоточный    : {thr_time:.4f}")
    print(f"  Многопроцессный  : {proc_time:.4f}")

R
