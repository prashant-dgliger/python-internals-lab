"""
Garbage Collection in Python
=============================

While reference counting handles most memory cleanup, Python also has
a cyclic garbage collector to handle circular references.

The gc module provides control over the garbage collector.
"""

import gc
import sys


def demo_circular_reference():
    """
    Demonstrate circular references that reference counting can't handle.
    """
    print("Circular Reference Demo:")
    print("=" * 40)
    
    # Create a circular reference
    class Node:
        def __init__(self, name):
            self.name = name
            self.reference = None
        
        def __del__(self):
            print(f"  Node '{self.name}' is being deleted")
    
    # Create two nodes that reference each other
    node1 = Node("A")
    node2 = Node("B")
    node1.reference = node2
    node2.reference = node1
    
    print(f"Created circular reference: A -> B -> A")
    print(f"Reference count of node1: {sys.getrefcount(node1) - 1}")
    
    # Delete our references
    del node1
    del node2
    print("\nDeleted local references, but objects still exist due to cycle")
    
    # Force garbage collection
    print("\nRunning garbage collector...")
    collected = gc.collect()
    print(f"Objects collected: {collected}")


def demo_gc_control():
    """
    Demonstrate garbage collector control functions.
    """
    print("\n\nGarbage Collector Control:")
    print("=" * 40)
    
    # Check if gc is enabled
    print(f"GC enabled: {gc.isenabled()}")
    
    # Get collection thresholds
    thresholds = gc.get_threshold()
    print(f"GC thresholds: {thresholds}")
    print("  (generation 0, 1, 2 thresholds)")
    
    # Get counts for each generation
    counts = gc.get_count()
    print(f"Current counts: {counts}")
    print("  (objects in gen 0, 1, 2)")
    
    # Disable and re-enable GC (use with caution!)
    gc.disable()
    print(f"\nGC disabled: {not gc.isenabled()}")
    gc.enable()
    print(f"GC re-enabled: {gc.isenabled()}")


def demo_gc_generations():
    """
    Python's GC uses generational collection.
    
    - Generation 0: Newly created objects
    - Generation 1: Survived one collection
    - Generation 2: Long-lived objects
    """
    print("\n\nGenerational Garbage Collection:")
    print("=" * 40)
    
    # Create some objects
    objects = [list(range(100)) for _ in range(1000)]
    
    print(f"Created 1000 list objects")
    print(f"Counts before collection: {gc.get_count()}")
    
    # Collect generation 0
    gc.collect(0)
    print(f"After gen 0 collection: {gc.get_count()}")
    
    # Full collection
    gc.collect()
    print(f"After full collection: {gc.get_count()}")
    
    del objects
    gc.collect()
    print(f"After deleting objects: {gc.get_count()}")


def demo_weakref():
    """
    Weak references don't prevent garbage collection.
    Useful for caches and avoiding circular references.
    """
    import weakref
    
    print("\n\nWeak References:")
    print("=" * 40)
    
    class ExpensiveObject:
        def __init__(self, value):
            self.value = value
        
        def __repr__(self):
            return f"ExpensiveObject({self.value})"
    
    # Create object and weak reference
    obj = ExpensiveObject(42)
    weak = weakref.ref(obj)
    
    print(f"Object: {obj}")
    print(f"Weak reference: {weak}")
    print(f"Accessing via weak ref: {weak()}")
    
    # Delete the strong reference
    del obj
    gc.collect()
    
    print(f"\nAfter deleting strong reference:")
    print(f"Weak reference returns: {weak()}")  # Returns None


if __name__ == "__main__":
    demo_circular_reference()
    demo_gc_control()
    demo_gc_generations()
    demo_weakref()
