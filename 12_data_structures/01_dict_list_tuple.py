"""
Dict, List, and Tuple - Internal Differences
=============================================

Understanding how these data structures work internally helps
write more efficient Python code.
"""

import sys
import timeit


def demo_list_internals():
    """Explain list internal structure."""
    
    print("=" * 60)
    print("LIST INTERNALS")
    print("=" * 60)
    
    print("""
LIST STRUCTURE:
───────────────
Python list is a DYNAMIC ARRAY (not linked list!)

┌─────────────────────────────────────────────────────────────┐
│                     LIST OBJECT                              │
├─────────────────────────────────────────────────────────────┤
│  ob_refcnt    │ Reference count                             │
│  ob_type      │ Pointer to list type                        │
│  ob_size      │ Number of elements (len())                  │
│  allocated    │ Capacity (slots allocated)                  │
│  ob_item      │ Pointer to array of PyObject pointers       │
└───────────────┼─────────────────────────────────────────────┘
                │
                ▼
        ┌─────┬─────┬─────┬─────┬─────┬─────┐
        │ ptr │ ptr │ ptr │ ptr │ ... │ ... │  ← Array of pointers
        └──┬──┴──┬──┴──┬──┴──┬──┴─────┴─────┘
           │     │     │     │
           ▼     ▼     ▼     ▼
          obj0  obj1  obj2  obj3  (actual Python objects)

KEY CHARACTERISTICS:
────────────────────
• Stores POINTERS to objects (not objects themselves)
• Over-allocates to amortize append cost
• Growth pattern: 0, 4, 8, 16, 24, 32, 40, 52, 64, 76, ...
""")
    
    # Show growth pattern
    lst = []
    last_size = sys.getsizeof(lst)
    print("\nList growth pattern:")
    for i in range(20):
        lst.append(i)
        current_size = sys.getsizeof(lst)
        if current_size != last_size:
            print(f"  Length {len(lst):2d}: Size {current_size:4d} bytes "
                  f"(+{current_size - last_size:3d})")
            last_size = current_size


def demo_tuple_internals():
    """Explain tuple internal structure."""
    
    print("\n" + "=" * 60)
    print("TUPLE INTERNALS")
    print("=" * 60)
    
    print("""
TUPLE STRUCTURE:
────────────────
Tuple is a FIXED-SIZE array (immutable!)

┌─────────────────────────────────────────────────────────────┐
│                    TUPLE OBJECT                              │
├─────────────────────────────────────────────────────────────┤
│  ob_refcnt    │ Reference count                             │
│  ob_type      │ Pointer to tuple type                       │
│  ob_size      │ Number of elements (len())                  │
│  ob_item[0]   │ Pointer to first element                    │
│  ob_item[1]   │ Pointer to second element                   │
│  ...          │ ...                                         │
│  ob_item[n-1] │ Pointer to last element                     │
└───────────────┴─────────────────────────────────────────────┘

Note: ob_item is embedded IN the object (not separate allocation)

KEY CHARACTERISTICS:
────────────────────
• IMMUTABLE (can't change after creation)
• No over-allocation (exact size)
• More memory efficient than list
• Hashable if all elements hashable
• Small tuples (0-20 elements) are cached
""")
    
    # Compare sizes
    print("\nList vs Tuple memory usage:")
    for n in [0, 1, 5, 10]:
        lst = list(range(n))
        tup = tuple(range(n))
        print(f"  {n} elements: List={sys.getsizeof(lst):4d} bytes, "
              f"Tuple={sys.getsizeof(tup):4d} bytes")


def demo_dict_internals():
    """Explain dict internal structure."""
    
    print("\n" + "=" * 60)
    print("DICT INTERNALS")
    print("=" * 60)
    
    print("""
DICT STRUCTURE (Python 3.7+):
─────────────────────────────
Python dict uses HASH TABLE with open addressing.
Since 3.7: Maintains INSERTION ORDER!

Structure has two arrays:

1. SPARSE INDEX TABLE (hash table)
   ┌─────┬─────┬─────┬─────┬─────┬─────┬─────┬─────┐
   │  2  │ -1  │  0  │ -1  │  1  │ -1  │ -1  │ -1  │
   └─────┴─────┴─────┴─────┴─────┴─────┴─────┴─────┘
     ↑ indices into entries array (-1 = empty)

2. DENSE ENTRIES ARRAY (in insertion order)
   ┌──────────────────────────────────────────────────┐
   │ Index 0: hash=..., key='a', value=1             │
   │ Index 1: hash=..., key='c', value=3             │
   │ Index 2: hash=..., key='b', value=2             │
   └──────────────────────────────────────────────────┘

LOOKUP PROCESS:
───────────────
1. Compute hash(key)
2. Index = hash % table_size
3. Look in sparse table for entry index
4. Compare key with entry's key
5. If match → found! If not → probe next slot

COLLISION RESOLUTION:
─────────────────────
Uses "perturbation" probing:
    next_index = (5 * index + perturb + 1) % size
    perturb >>= 5
""")
    
    # Show hash function
    print("\nHash values of common keys:")
    for key in ['a', 'b', 'hello', 1, 2, (1, 2)]:
        print(f"  hash({key!r:10}) = {hash(key)}")


def demo_performance_comparison():
    """Compare performance characteristics."""
    
    print("\n" + "=" * 60)
    print("PERFORMANCE COMPARISON")
    print("=" * 60)
    
    print("""
TIME COMPLEXITY:
────────────────
┌───────────────────┬─────────┬─────────┬─────────┐
│ Operation         │  List   │  Tuple  │  Dict   │
├───────────────────┼─────────┼─────────┼─────────┤
│ Index access [i]  │  O(1)   │  O(1)   │   N/A   │
│ Key access [key]  │   N/A   │   N/A   │  O(1)*  │
│ Append/Add        │  O(1)*  │   N/A   │  O(1)*  │
│ Insert at start   │  O(n)   │   N/A   │  O(1)   │
│ Delete item       │  O(n)   │   N/A   │  O(1)*  │
│ Contains (in)     │  O(n)   │  O(n)   │  O(1)*  │
│ Iterate           │  O(n)   │  O(n)   │  O(n)   │
│ Get length        │  O(1)   │  O(1)   │  O(1)   │
│ Sort              │O(n log n)│  N/A   │   N/A   │
└───────────────────┴─────────┴─────────┴─────────┘
* = amortized, average case
""")
    
    # Timing examples
    print("Actual timings for membership test (in):")
    
    sizes = [100, 10000]
    for size in sizes:
        lst = list(range(size))
        tup = tuple(range(size))
        dct = {i: None for i in range(size)}
        st = set(range(size))
        
        # Search for last element (worst case for list/tuple)
        target = size - 1
        
        list_time = timeit.timeit(
            lambda: target in lst, number=10000) * 100
        tuple_time = timeit.timeit(
            lambda: target in tup, number=10000) * 100
        dict_time = timeit.timeit(
            lambda: target in dct, number=10000) * 100
        set_time = timeit.timeit(
            lambda: target in st, number=10000) * 100
        
        print(f"\n  Size {size}:")
        print(f"    List:  {list_time:.2f} µs")
        print(f"    Tuple: {tuple_time:.2f} µs")
        print(f"    Dict:  {dict_time:.2f} µs")
        print(f"    Set:   {set_time:.2f} µs")


def demo_memory_comparison():
    """Compare memory usage."""
    
    print("\n" + "=" * 60)
    print("MEMORY COMPARISON")
    print("=" * 60)
    
    n = 1000
    lst = list(range(n))
    tup = tuple(range(n))
    dct = {i: i for i in range(n)}
    st = set(range(n))
    
    print(f"Storing {n} integers:")
    print(f"  List:  {sys.getsizeof(lst):6} bytes")
    print(f"  Tuple: {sys.getsizeof(tup):6} bytes")
    print(f"  Dict:  {sys.getsizeof(dct):6} bytes")
    print(f"  Set:   {sys.getsizeof(st):6} bytes")
    
    print("""
Note: These sizes don't include the objects themselves,
just the container overhead. Actual memory is higher.
""")


def demo_when_to_use_what():
    """Guidelines for choosing data structure."""
    
    print("\n" + "=" * 60)
    print("WHEN TO USE WHAT")
    print("=" * 60)
    
    print("""
USE LIST WHEN:
──────────────
✓ Need to modify contents (add, remove, change)
✓ Order matters
✓ Will iterate many times
✓ Need index-based access
✓ Duplicates are allowed

    Examples: stack, queue, dynamic collections

USE TUPLE WHEN:
───────────────
✓ Data won't change (immutable)
✓ Want to use as dict key
✓ Return multiple values from function
✓ Memory efficiency matters
✓ Data integrity important

    Examples: coordinates, RGB colors, database rows

USE DICT WHEN:
──────────────
✓ Need key-value mapping
✓ Fast lookup by key is important
✓ Keys are unique
✓ Order matters (Python 3.7+)

    Examples: configuration, caching, counting

USE SET WHEN:
─────────────
✓ Need unique elements
✓ Membership testing is frequent
✓ Need set operations (union, intersection)
✓ Order doesn't matter

    Examples: removing duplicates, tag systems
""")


def demo_dict_list_tuple_facts():
    """Key facts about these data structures."""
    
    print("\n" + "=" * 60)
    print("KEY FACTS TO REMEMBER")
    print("=" * 60)
    
    print("""
📌 LIST FACTS:
• Dynamic array, not linked list
• Over-allocates for O(1) amortized append
• Stores pointers to objects
• Mutable - can change contents
• O(n) for insert/delete at beginning
• O(n) for membership test (in)

📌 TUPLE FACTS:
• Fixed-size immutable array
• No over-allocation (memory efficient)
• Embedded in object (no separate allocation)
• Hashable if elements are hashable
• Small tuples are cached for reuse
• Can be dict key; list cannot

📌 DICT FACTS:
• Hash table with open addressing
• Maintains insertion order (3.7+)
• Two arrays: sparse index + dense entries
• O(1) average for lookup/insert/delete
• Keys must be hashable
• Resizes at 2/3 capacity

📌 PERFORMANCE RULES:
• Need fast membership test? → dict/set
• Need ordered sequence? → list/tuple
• Need immutability? → tuple
• Need key-value pairs? → dict
• Need to modify often? → list

📌 MEMORY RULES:
• Fixed data? → tuple (most efficient)
• Growing data? → list (will over-allocate)
• Key-value? → dict (has overhead)
• Unique values? → set (hash table overhead)
""")


if __name__ == "__main__":
    demo_list_internals()
    demo_tuple_internals()
    demo_dict_internals()
    demo_performance_comparison()
    demo_memory_comparison()
    demo_when_to_use_what()
    demo_dict_list_tuple_facts()
