"""
Reference Counting in Python
============================

Python uses reference counting as its primary memory management technique.
Every object has a reference count that tracks how many references point to it.
When the count drops to zero, the memory is immediately freed.

Key functions:
- sys.getrefcount(): Get reference count of an object
- id(): Get memory address of an object
- sys.getsizeof(): Get size of an object in bytes
"""

import sys

def demo_reference_counting():
    """Demonstrate how reference counting works."""
    
    # Create an object
    my_list = [1, 2, 3]
    
    # getrefcount returns count + 1 (the function argument is a reference too)
    print(f"Reference count of my_list: {sys.getrefcount(my_list)}")
    
    # Create another reference to the same object
    another_ref = my_list
    print(f"After creating another_ref: {sys.getrefcount(my_list)}")
    
    # Verify they point to the same object
    print(f"Same object? {id(my_list) == id(another_ref)}")
    print(f"Memory address: {hex(id(my_list))}")
    
    # Delete a reference
    del another_ref
    print(f"After deleting another_ref: {sys.getrefcount(my_list)}")


def demo_integer_caching():
    """
    Python caches small integers (-5 to 256) for performance.
    This means these integers share the same memory address.
    """
    a = 100
    b = 100
    print(f"\nInteger Caching Demo:")
    print(f"a = 100, b = 100")
    print(f"id(a) == id(b): {id(a) == id(b)}")  # True - same cached object
    
    # Large integers are not cached
    x = 1000
    y = 1000
    print(f"\nx = 1000, y = 1000")
    print(f"id(x) == id(y): {id(x) == id(y)}")  # May be False


def demo_object_sizes():
    """Explore memory sizes of different Python objects."""
    
    print("\nObject Sizes (in bytes):")
    print(f"Empty list: {sys.getsizeof([])}")
    print(f"List with 1 item: {sys.getsizeof([1])}")
    print(f"List with 10 items: {sys.getsizeof(list(range(10)))}")
    print(f"Empty dict: {sys.getsizeof({})}")
    print(f"Empty string: {sys.getsizeof('')}")
    print(f"Integer 0: {sys.getsizeof(0)}")
    print(f"Integer 1000: {sys.getsizeof(1000)}")
    print(f"Float 0.0: {sys.getsizeof(0.0)}")


if __name__ == "__main__":
    demo_reference_counting()
    demo_integer_caching()
    demo_object_sizes()
