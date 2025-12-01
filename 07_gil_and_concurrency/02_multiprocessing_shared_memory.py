"""
Multiprocessing: Shared Memory and Serialization
=================================================

Multiprocessing bypasses the GIL by using separate processes.
Understanding how processes share data and communicate is essential.
"""

import multiprocessing as mp
from multiprocessing import shared_memory
import pickle
import sys
import os
import time


def demo_process_isolation():
    """Demonstrate that processes have separate memory spaces."""
    
    print("=" * 60)
    print("PROCESS ISOLATION")
    print("=" * 60)
    
    shared_list = [1, 2, 3]
    
    def modify_list():
        shared_list.append(4)  # Modifies copy, not original!
        print(f"  Child process list: {shared_list} (PID: {os.getpid()})")
    
    print(f"Parent before: {shared_list} (PID: {os.getpid()})")
    
    p = mp.Process(target=modify_list)
    p.start()
    p.join()
    
    print(f"Parent after: {shared_list}")
    
    print("""
KEY INSIGHT:
────────────
• Each process has its OWN memory space
• Variables are COPIED to child process
• Changes in child DON'T affect parent
• This is why multiprocessing bypasses GIL!
""")


def demo_serialization_pickle():
    """Explain how data is serialized between processes."""
    
    print("\n" + "=" * 60)
    print("SERIALIZATION WITH PICKLE")
    print("=" * 60)
    
    print("""
HOW DATA IS SHARED BETWEEN PROCESSES:
─────────────────────────────────────
When you pass data to a child process or through a Queue:
1. Data is SERIALIZED (pickled) in parent
2. Bytes are sent via IPC (pipe, socket, etc.)
3. Data is DESERIALIZED (unpickled) in child

This is expensive! Serialization has overhead.
""")
    
    # Show pickle in action
    import pickle
    
    data = {"name": "Alice", "scores": [95, 87, 92]}
    
    # Serialize
    pickled = pickle.dumps(data)
    print(f"Original data: {data}")
    print(f"Pickled size: {len(pickled)} bytes")
    print(f"Pickled preview: {pickled[:50]}...")
    
    # Deserialize
    unpickled = pickle.loads(pickled)
    print(f"Unpickled: {unpickled}")
    
    # What CAN'T be pickled
    print("""
WHAT CAN BE PICKLED:
✓ Basic types (int, float, str, bytes)
✓ Collections (list, dict, tuple, set)
✓ Most classes and instances
✓ Functions defined at module level

WHAT CAN'T BE PICKLED:
✗ Lambda functions
✗ Nested functions (closures)
✗ Open file handles
✗ Database connections
✗ Running threads
""")


def demo_communication_mechanisms():
    """Show different ways processes communicate."""
    
    print("\n" + "=" * 60)
    print("INTER-PROCESS COMMUNICATION (IPC)")
    print("=" * 60)
    
    print("""
COMMUNICATION MECHANISMS:
─────────────────────────

1. QUEUES (multiprocessing.Queue)
   ┌─────────────┐      ┌─────────────┐
   │   Parent    │──────│    Queue    │──────│   Child    │
   │  (Producer) │ put  │   (FIFO)    │ get  │ (Consumer) │
   └─────────────┘      └─────────────┘      └────────────┘
   • Thread-safe, process-safe
   • Uses pickle internally
   • Blocking or non-blocking operations

2. PIPES (multiprocessing.Pipe)
   ┌─────────────┐                    ┌─────────────┐
   │   Process   │◄──── Pipe ────────►│   Process   │
   │      A      │ send/recv (duplex) │      B      │
   └─────────────┘                    └─────────────┘
   • Two-way communication
   • Not process-safe (use with 2 processes only)
   • Lower overhead than Queue

3. SHARED MEMORY (multiprocessing.Value/Array)
   ┌─────────────┐      ┌─────────────┐      ┌─────────────┐
   │   Process   │      │   Shared    │      │   Process   │
   │      A      │◄────►│   Memory    │◄────►│      B      │
   └─────────────┘      └─────────────┘      └─────────────┘
   • No serialization needed
   • Fastest method
   • Limited to simple types (ctypes)
   • Need synchronization (locks)
""")


def demo_queue_example():
    """Demonstrate Queue communication."""
    
    print("\n" + "=" * 60)
    print("QUEUE EXAMPLE")
    print("=" * 60)
    
    def producer(queue, items):
        for item in items:
            print(f"  Producer putting: {item}")
            queue.put(item)
            time.sleep(0.1)
        queue.put(None)  # Sentinel to signal done
    
    def consumer(queue):
        while True:
            item = queue.get()
            if item is None:
                break
            print(f"  Consumer got: {item}")
    
    queue = mp.Queue()
    items = [1, 2, 3, 4, 5]
    
    p1 = mp.Process(target=producer, args=(queue, items))
    p2 = mp.Process(target=consumer, args=(queue,))
    
    p1.start()
    p2.start()
    p1.join()
    p2.join()


def demo_shared_memory_value():
    """Demonstrate shared memory with Value."""
    
    print("\n" + "=" * 60)
    print("SHARED MEMORY WITH VALUE")
    print("=" * 60)
    
    def increment(counter, lock, n):
        for _ in range(n):
            with lock:
                counter.value += 1
    
    counter = mp.Value('i', 0)  # 'i' = signed int
    lock = mp.Lock()
    
    processes = []
    for _ in range(4):
        p = mp.Process(target=increment, args=(counter, lock, 1000))
        processes.append(p)
        p.start()
    
    for p in processes:
        p.join()
    
    print(f"Final counter value: {counter.value}")
    print(f"Expected: {4 * 1000}")
    
    print("""
VALUE TYPE CODES:
─────────────────
'i' = signed int
'd' = double (float)
'c' = char
'b' = signed char
'B' = unsigned char
(From ctypes module)
""")


def demo_shared_memory_array():
    """Demonstrate shared memory with Array."""
    
    print("\n" + "=" * 60)
    print("SHARED MEMORY WITH ARRAY")
    print("=" * 60)
    
    def double_values(arr, lock):
        with lock:
            for i in range(len(arr)):
                arr[i] *= 2
    
    arr = mp.Array('i', [1, 2, 3, 4, 5])
    lock = mp.Lock()
    
    print(f"Before: {list(arr)}")
    
    p = mp.Process(target=double_values, args=(arr, lock))
    p.start()
    p.join()
    
    print(f"After: {list(arr)}")


def demo_shared_memory_module():
    """Demonstrate the shared_memory module (Python 3.8+)."""
    
    print("\n" + "=" * 60)
    print("SHARED MEMORY MODULE (Python 3.8+)")
    print("=" * 60)
    
    try:
        # Create shared memory block
        shm = shared_memory.SharedMemory(create=True, size=100)
        
        print(f"Shared memory name: {shm.name}")
        print(f"Size: {shm.size} bytes")
        
        # Write data
        shm.buf[0:5] = bytearray([1, 2, 3, 4, 5])
        print(f"Written: {list(shm.buf[0:5])}")
        
        # Another process could attach with:
        # existing_shm = shared_memory.SharedMemory(name=shm.name)
        
        # Cleanup
        shm.close()
        shm.unlink()  # Delete the shared memory
        
        print("""
ADVANTAGES OF SHARED MEMORY MODULE:
───────────────────────────────────
• No serialization overhead
• Arbitrary byte access
• NumPy arrays can use it directly
• Can be named (persist across processes)
""")
    except Exception as e:
        print(f"Shared memory example skipped: {e}")


def demo_manager():
    """Demonstrate Manager for complex shared objects."""
    
    print("\n" + "=" * 60)
    print("MANAGER FOR COMPLEX OBJECTS")
    print("=" * 60)
    
    def add_to_list(shared_list, items):
        for item in items:
            shared_list.append(item)
    
    def update_dict(shared_dict, updates):
        shared_dict.update(updates)
    
    with mp.Manager() as manager:
        shared_list = manager.list([1, 2, 3])
        shared_dict = manager.dict({'a': 1})
        
        p1 = mp.Process(target=add_to_list, args=(shared_list, [4, 5, 6]))
        p2 = mp.Process(target=update_dict, args=(shared_dict, {'b': 2, 'c': 3}))
        
        p1.start()
        p2.start()
        p1.join()
        p2.join()
        
        print(f"Shared list: {list(shared_list)}")
        print(f"Shared dict: {dict(shared_dict)}")
    
    print("""
MANAGER PROVIDES:
─────────────────
• list, dict, Namespace, Lock, Event, Queue, etc.
• Proxy objects that sync across processes
• Easy to use but has overhead (uses a server process)
• Changes visible across all processes
""")


def demo_shared_memory_facts():
    """Key facts about multiprocessing and shared memory."""
    
    print("\n" + "=" * 60)
    print("KEY FACTS: SHARED MEMORY & SERIALIZATION")
    print("=" * 60)
    
    print("""
📌 FACTS TO REMEMBER:

1. PROCESS ISOLATION
   • Each process has separate memory
   • Variables are copied (fork/spawn)
   • This is WHY multiprocessing bypasses GIL

2. SERIALIZATION (PICKLE)
   • Default way to pass data between processes
   • Queue and Pipe use pickle internally
   • Overhead: serialize → transmit → deserialize
   • Some objects can't be pickled

3. SHARED MEMORY
   • Value/Array: Simple ctypes in shared memory
   • SharedMemory module: Raw byte access (3.8+)
   • No serialization overhead
   • Requires synchronization (locks)

4. IPC MECHANISMS
   • Queue: FIFO, process-safe, uses pickle
   • Pipe: Two-way, faster than Queue
   • Shared Memory: Fastest, most complex

5. MANAGER
   • High-level shared objects (list, dict)
   • Uses proxy pattern
   • Convenient but slower than low-level

6. SYNCHRONIZATION
   • Always use locks with shared memory
   • Race conditions still possible
   • Lock, RLock, Semaphore, Event, Condition

7. COMMON PATTERNS
   • Pool.map: Parallel map (auto-handles communication)
   • Queue: Producer-consumer
   • Shared Value: Simple counters
   • Manager: Complex shared state
""")


if __name__ == "__main__":
    demo_process_isolation()
    demo_serialization_pickle()
    demo_communication_mechanisms()
    demo_queue_example()
    demo_shared_memory_value()
    demo_shared_memory_array()
    demo_shared_memory_module()
    demo_manager()
    demo_shared_memory_facts()
