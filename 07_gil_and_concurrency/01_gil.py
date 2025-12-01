"""
The Global Interpreter Lock (GIL)
=================================

The GIL is a mutex that protects access to Python objects,
preventing multiple threads from executing Python bytecode simultaneously.

Key points:
- Only one thread executes Python code at a time
- CPU-bound tasks don't benefit from threading
- I/O-bound tasks can benefit from threading
- Use multiprocessing for CPU-bound parallelism
"""

import threading
import multiprocessing
import time
import sys


def demo_gil_basics():
    """Understand basic GIL behavior."""
    
    print("GIL Basics:")
    print("=" * 40)
    
    print("""
The GIL (Global Interpreter Lock) is a mutex in CPython that:
1. Protects access to Python objects
2. Prevents race conditions in the interpreter
3. Makes single-threaded programs fast
4. Limits multi-threaded CPU-bound programs

The GIL is released:
- During I/O operations
- By C extensions (like NumPy)
- Every sys.getswitchinterval() seconds (default: 5ms)
""")
    
    print(f"Switch interval: {sys.getswitchinterval()} seconds")


def demo_threading_cpu_bound():
    """Show that threading doesn't help CPU-bound tasks."""
    
    print("\n\nThreading with CPU-bound Tasks:")
    print("=" * 40)
    
    def cpu_intensive(n):
        """A CPU-intensive function."""
        count = 0
        for i in range(n):
            count += i * i
        return count
    
    n = 5_000_000
    
    # Single-threaded
    start = time.perf_counter()
    cpu_intensive(n)
    cpu_intensive(n)
    single_time = time.perf_counter() - start
    
    # Multi-threaded
    start = time.perf_counter()
    t1 = threading.Thread(target=cpu_intensive, args=(n,))
    t2 = threading.Thread(target=cpu_intensive, args=(n,))
    t1.start()
    t2.start()
    t1.join()
    t2.join()
    multi_time = time.perf_counter() - start
    
    print(f"Single-threaded: {single_time:.3f}s")
    print(f"Multi-threaded:  {multi_time:.3f}s")
    print(f"Speedup: {single_time/multi_time:.2f}x")
    print("\nNotice: Threading doesn't help (or may even hurt) due to GIL!")


def demo_threading_io_bound():
    """Show that threading helps I/O-bound tasks."""
    
    print("\n\nThreading with I/O-bound Tasks:")
    print("=" * 40)
    
    def io_operation(duration):
        """Simulate an I/O operation."""
        time.sleep(duration)
        return duration
    
    duration = 0.1
    
    # Single-threaded
    start = time.perf_counter()
    io_operation(duration)
    io_operation(duration)
    io_operation(duration)
    single_time = time.perf_counter() - start
    
    # Multi-threaded
    start = time.perf_counter()
    threads = [
        threading.Thread(target=io_operation, args=(duration,))
        for _ in range(3)
    ]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    multi_time = time.perf_counter() - start
    
    print(f"Single-threaded: {single_time:.3f}s")
    print(f"Multi-threaded:  {multi_time:.3f}s")
    print(f"Speedup: {single_time/multi_time:.2f}x")
    print("\nNotice: Threading helps because GIL is released during I/O!")


def demo_multiprocessing():
    """Use multiprocessing to bypass the GIL."""
    
    print("\n\nMultiprocessing (Bypassing GIL):")
    print("=" * 40)
    
    def cpu_intensive(n):
        """A CPU-intensive function."""
        count = 0
        for i in range(n):
            count += i * i
        return count
    
    n = 5_000_000
    
    # Single process
    start = time.perf_counter()
    cpu_intensive(n)
    cpu_intensive(n)
    single_time = time.perf_counter() - start
    
    # Multi-process
    start = time.perf_counter()
    with multiprocessing.Pool(2) as pool:
        pool.map(cpu_intensive, [n, n])
    multi_time = time.perf_counter() - start
    
    print(f"Single process: {single_time:.3f}s")
    print(f"Multi-process:  {multi_time:.3f}s")
    print(f"Speedup: {single_time/multi_time:.2f}x")
    print("\nNotice: Multiprocessing achieves actual parallelism!")


def demo_thread_safety():
    """Demonstrate thread safety issues."""
    
    print("\n\nThread Safety:")
    print("=" * 40)
    
    # Unsafe counter
    class UnsafeCounter:
        def __init__(self):
            self.value = 0
        
        def increment(self):
            # This is NOT atomic!
            current = self.value
            self.value = current + 1
    
    # Safe counter with lock
    class SafeCounter:
        def __init__(self):
            self.value = 0
            self.lock = threading.Lock()
        
        def increment(self):
            with self.lock:
                current = self.value
                self.value = current + 1
    
    def run_increments(counter, n):
        for _ in range(n):
            counter.increment()
    
    n_threads = 10
    n_increments = 10000
    
    # Test unsafe counter
    unsafe = UnsafeCounter()
    threads = [
        threading.Thread(target=run_increments, args=(unsafe, n_increments))
        for _ in range(n_threads)
    ]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    
    # Test safe counter
    safe = SafeCounter()
    threads = [
        threading.Thread(target=run_increments, args=(safe, n_increments))
        for _ in range(n_threads)
    ]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    
    expected = n_threads * n_increments
    print(f"Expected count: {expected}")
    print(f"Unsafe counter: {unsafe.value} (lost {expected - unsafe.value})")
    print(f"Safe counter:   {safe.value}")


def demo_concurrent_futures():
    """Use concurrent.futures for high-level parallelism."""
    
    print("\n\nconcurrent.futures:")
    print("=" * 40)
    
    from concurrent.futures import ThreadPoolExecutor, ProcessPoolExecutor
    
    def task(n):
        return sum(i * i for i in range(n))
    
    numbers = [100000, 200000, 300000, 400000]
    
    # ThreadPoolExecutor
    print("ThreadPoolExecutor:")
    start = time.perf_counter()
    with ThreadPoolExecutor(max_workers=4) as executor:
        results = list(executor.map(task, numbers))
    print(f"  Time: {time.perf_counter() - start:.3f}s")
    
    # ProcessPoolExecutor
    print("\nProcessPoolExecutor:")
    start = time.perf_counter()
    with ProcessPoolExecutor(max_workers=4) as executor:
        results = list(executor.map(task, numbers))
    print(f"  Time: {time.perf_counter() - start:.3f}s")


def demo_when_to_use_what():
    """Summary of when to use threading vs multiprocessing."""
    
    print("\n\nWhen to Use What:")
    print("=" * 40)
    
    print("""
Use THREADING when:
  ✓ I/O-bound tasks (network, disk, sleep)
  ✓ Need to share state easily
  ✓ Lower memory overhead needed
  ✓ Many concurrent connections

Use MULTIPROCESSING when:
  ✓ CPU-bound tasks (computation)
  ✓ Need true parallelism
  ✓ Can serialize data between processes
  ✓ Have multiple CPU cores to utilize

Use ASYNCIO when:
  ✓ Many I/O-bound tasks
  ✓ Single-threaded is preferred
  ✓ Need high concurrency with low overhead
  ✓ Working with async libraries

The GIL will likely remain in CPython because:
  - Removing it would slow single-threaded code
  - Many C extensions depend on it
  - Workarounds exist (multiprocessing, async)
  - Work is ongoing on "free-threaded" Python
""")


if __name__ == "__main__":
    demo_gil_basics()
    demo_threading_cpu_bound()
    demo_threading_io_bound()
    
    # Only run multiprocessing demo if not in a multiprocessing context
    if __name__ == "__main__":
        demo_multiprocessing()
    
    demo_thread_safety()
    demo_concurrent_futures()
    demo_when_to_use_what()
