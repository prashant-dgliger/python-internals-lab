"""
Memory Leaks in Python
======================

Despite automatic garbage collection, Python can still have memory leaks.
Understanding common causes helps prevent and debug them.
"""

import gc
import sys
import weakref
import tracemalloc


def demo_what_are_memory_leaks():
    """Explain memory leaks in Python."""
    
    print("=" * 60)
    print("WHAT ARE MEMORY LEAKS IN PYTHON?")
    print("=" * 60)
    
    print("""
DEFINITION:
───────────
A memory leak occurs when memory is allocated but never freed,
causing memory usage to grow over time.

IN PYTHON:
──────────
Python has garbage collection, so "true" leaks are rare.
But "logical leaks" are common - where objects are kept alive
longer than needed due to lingering references.

SYMPTOMS:
─────────
• Memory usage grows over time
• OutOfMemoryError in long-running processes
• Slow performance as memory fills
• Process killed by OS (OOM killer)

COMMON CAUSES:
──────────────
1. Circular references (with __del__)
2. Global caches that grow unbounded
3. Forgotten event handlers/callbacks
4. Closures capturing large objects
5. C extension memory not freed
6. Large objects held in exception tracebacks
""")


def demo_circular_reference_leak():
    """Demonstrate circular reference memory issues."""
    
    print("\n" + "=" * 60)
    print("CIRCULAR REFERENCES WITH __del__")
    print("=" * 60)
    
    class Node:
        def __init__(self, name):
            self.name = name
            self.reference = None
        
        def __del__(self):
            print(f"  Node '{self.name}' is being deleted")
    
    # Create circular reference
    node1 = Node("A")
    node2 = Node("B")
    node1.reference = node2
    node2.reference = node1
    
    print("Created circular reference A <-> B")
    print(f"Objects before deletion: {len(gc.get_objects())}")
    
    # Delete our references
    del node1
    del node2
    
    print("Deleted local references...")
    
    # Force GC
    collected = gc.collect()
    print(f"GC collected {collected} objects")
    
    print("""
NOTE ON PYTHON 3.4+:
────────────────────
• Python can now collect cycles with __del__ (PEP 442)
• But it's still best to avoid __del__ and cycles
• Use weakref for parent-child relationships
""")


def demo_global_cache_leak():
    """Demonstrate unbounded cache memory leak."""
    
    print("\n" + "=" * 60)
    print("UNBOUNDED CACHE LEAK")
    print("=" * 60)
    
    # BAD: Unbounded cache grows forever
    bad_cache = {}
    
    def get_data_bad(key):
        if key not in bad_cache:
            # Simulate expensive data (1KB per entry)
            bad_cache[key] = "x" * 1024
        return bad_cache[key]
    
    # Simulate many unique requests
    for i in range(1000):
        get_data_bad(f"key_{i}")
    
    print(f"Bad cache size: {len(bad_cache)} entries")
    print(f"Memory used: ~{len(bad_cache) * 1024 // 1024} KB")
    
    # GOOD: Bounded cache with LRU
    from functools import lru_cache
    
    @lru_cache(maxsize=100)  # Limited size!
    def get_data_good(key):
        return "x" * 1024
    
    for i in range(1000):
        get_data_good(f"key_{i}")
    
    print(f"\nGood cache (LRU) max size: 100 entries")
    print(f"Cache info: {get_data_good.cache_info()}")
    
    print("""
SOLUTIONS:
──────────
1. Use lru_cache with maxsize
2. Implement cache eviction
3. Use WeakValueDictionary
4. Periodic cache clearing
""")


def demo_closure_leak():
    """Demonstrate closure capturing large objects."""
    
    print("\n" + "=" * 60)
    print("CLOSURE CAPTURING LARGE OBJECTS")
    print("=" * 60)
    
    def create_callback_bad():
        large_data = "x" * (1024 * 1024)  # 1MB
        
        def callback():
            # Uses large_data even if accidentally
            return len(large_data)
        
        return callback
    
    # Each callback holds 1MB in closure!
    callbacks_bad = [create_callback_bad() for _ in range(10)]
    
    print(f"Created {len(callbacks_bad)} callbacks")
    print(f"Each callback holds ~1MB in closure")
    print(f"Total leaked: ~{len(callbacks_bad)} MB")
    
    # GOOD: Don't capture what you don't need
    def create_callback_good():
        large_data = "x" * (1024 * 1024)
        data_len = len(large_data)  # Extract what you need
        # large_data goes out of scope
        
        def callback():
            return data_len  # Only captures the length
        
        return callback
    
    print("""
SOLUTIONS:
──────────
1. Extract only needed data from large objects
2. Delete large objects after use
3. Use weakref if appropriate
4. Be mindful of what closures capture
""")


def demo_exception_traceback_leak():
    """Demonstrate memory held by exception tracebacks."""
    
    print("\n" + "=" * 60)
    print("EXCEPTION TRACEBACK MEMORY")
    print("=" * 60)
    
    last_exception = None
    
    def function_with_large_locals():
        large_data = list(range(100000))
        raise ValueError("Something went wrong")
    
    try:
        function_with_large_locals()
    except ValueError as e:
        last_exception = e
        # The exception holds a traceback
        # The traceback holds frame locals
        # Frame locals include large_data!
    
    print("Exception stored in last_exception")
    print(f"Traceback exists: {last_exception.__traceback__ is not None}")
    
    # The large_data list is kept alive!
    
    # SOLUTION: Clear traceback
    last_exception.__traceback__ = None
    # Or in Python 3.11+: last_exception = last_exception.with_traceback(None)
    
    print("""
SOLUTIONS:
──────────
1. Don't store exceptions long-term
2. Clear traceback: exc.__traceback__ = None
3. Use sys.exc_info() carefully (clear it)
4. In Python 3.11+: exc.with_traceback(None)
""")


def demo_finding_leaks_tracemalloc():
    """Use tracemalloc to find memory leaks."""
    
    print("\n" + "=" * 60)
    print("FINDING LEAKS WITH TRACEMALLOC")
    print("=" * 60)
    
    tracemalloc.start()
    
    # Take initial snapshot
    snapshot1 = tracemalloc.take_snapshot()
    
    # Allocate some memory
    leaky_list = []
    for i in range(1000):
        leaky_list.append(" " * 1000)  # 1KB strings
    
    # Take another snapshot
    snapshot2 = tracemalloc.take_snapshot()
    
    # Compare snapshots
    stats = snapshot2.compare_to(snapshot1, 'lineno')
    
    print("Top 3 memory increases:")
    for stat in stats[:3]:
        print(f"  {stat}")
    
    tracemalloc.stop()
    
    print("""
TRACEMALLOC USAGE:
──────────────────
import tracemalloc
tracemalloc.start()

# ... run code ...

snapshot = tracemalloc.take_snapshot()
top_stats = snapshot.statistics('lineno')

for stat in top_stats[:10]:
    print(stat)
""")


def demo_finding_leaks_gc():
    """Use gc module to find leaks."""
    
    print("\n" + "=" * 60)
    print("FINDING LEAKS WITH GC MODULE")
    print("=" * 60)
    
    gc.collect()  # Clean start
    
    # Enable debug output
    # gc.set_debug(gc.DEBUG_LEAK)
    
    class LeakyClass:
        instances = []  # Class-level list = potential leak!
        
        def __init__(self, name):
            self.name = name
            LeakyClass.instances.append(self)  # Self-reference!
    
    # Create objects
    for i in range(10):
        obj = LeakyClass(f"obj_{i}")
    
    # They're all still alive in instances list!
    print(f"Objects in instances list: {len(LeakyClass.instances)}")
    
    # Find what's referencing an object
    obj = LeakyClass.instances[0]
    referrers = gc.get_referrers(obj)
    print(f"Referrers of first object: {len(referrers)}")
    
    print("""
GC DEBUGGING TOOLS:
───────────────────
• gc.get_referrers(obj) - What references this object?
• gc.get_referents(obj) - What does this object reference?
• gc.get_objects() - All tracked objects
• gc.set_debug(gc.DEBUG_LEAK) - Print leak info
""")


def demo_memory_leak_facts():
    """Key facts about memory leaks."""
    
    print("\n" + "=" * 60)
    print("KEY FACTS: MEMORY LEAKS IN PYTHON")
    print("=" * 60)
    
    print("""
📌 MEMORY LEAK FACTS TO REMEMBER:

1. PYTHON'S GC ISN'T PERFECT
   • Collects unreachable objects
   • Can't collect objects that ARE reachable
   • "Logical leaks" = unintended references

2. COMMON CAUSES
   • Unbounded caches/caches without eviction
   • Circular references with __del__
   • Closures capturing large objects
   • Exception tracebacks holding references
   • Class-level lists storing instances
   • Forgotten event handlers

3. DETECTION TOOLS
   • tracemalloc: Track allocations by line
   • gc module: Find referrers/referents
   • memory_profiler: Line-by-line memory
   • objgraph: Visualize object graphs

4. PREVENTION
   • Use lru_cache with maxsize
   • Use weakref for back-references
   • Avoid __del__ methods
   • Clear exception tracebacks
   • Unregister event handlers

5. DEBUGGING STEPS
   a. Confirm leak exists (monitor memory over time)
   b. Use tracemalloc to find growth areas
   c. Use gc.get_referrers() to find what's holding refs
   d. Fix the reference chain

6. WEAKREF USE CASES
   • Caches: WeakValueDictionary
   • Callbacks: weak references to handlers
   • Parent-child: Parent strong → Child weak to parent

7. MEMORY ISN'T RETURNED TO OS
   • Python memory manager keeps freed memory
   • Process memory may not shrink
   • Arenas freed only when completely empty
""")


if __name__ == "__main__":
    demo_what_are_memory_leaks()
    demo_circular_reference_leak()
    demo_global_cache_leak()
    demo_closure_leak()
    demo_exception_traceback_leak()
    demo_finding_leaks_tracemalloc()
    demo_finding_leaks_gc()
    demo_memory_leak_facts()
