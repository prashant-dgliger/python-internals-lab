"""
PyMalloc and Memory Management
==============================

Python uses a sophisticated memory management system with multiple layers.
PyMalloc is Python's specialized memory allocator for small objects.
"""

import sys
import ctypes


def demo_memory_hierarchy():
    """Explain Python's memory allocation hierarchy."""
    
    print("=" * 60)
    print("PYTHON MEMORY ALLOCATION HIERARCHY")
    print("=" * 60)
    
    print("""
┌─────────────────────────────────────────────────────────────┐
│                    PYTHON MEMORY LAYERS                      │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  Layer 3: Object-specific allocators                        │
│           (int, float, list, dict, etc.)                    │
│                        ↓                                     │
│  Layer 2: Python Object Allocator (PyMalloc)                │
│           For objects ≤ 512 bytes                           │
│                        ↓                                     │
│  Layer 1: Python Memory Allocator                           │
│           Raw memory allocation                              │
│                        ↓                                     │
│  Layer 0: OS Memory Allocator                               │
│           malloc/free, mmap                                  │
│                        ↓                                     │
│  Hardware: Physical RAM                                      │
│                                                              │
└─────────────────────────────────────────────────────────────┘
""")


def demo_pymalloc_structure():
    """Explain PyMalloc's internal structure."""
    
    print("\n" + "=" * 60)
    print("PYMALLOC STRUCTURE: ARENAS, POOLS, BLOCKS")
    print("=" * 60)
    
    print("""
PyMalloc organizes memory in three levels:

1. ARENAS (256 KB each)
   ┌────────────────────────────────────────────┐
   │                  ARENA                      │
   │  (256 KB = 262,144 bytes)                  │
   │  • Requested from OS via mmap/malloc       │
   │  • Contains 64 pools                       │
   │  • Managed in a sorted list by free space  │
   └────────────────────────────────────────────┘
                        │
                        ▼
2. POOLS (4 KB each)
   ┌─────────────────────────────────────────────┐
   │                   POOL                       │
   │  (4 KB = 4,096 bytes = 1 memory page)       │
   │  • All blocks in a pool are same size       │
   │  • Size class: 8, 16, 24, ... 512 bytes    │
   │  • States: empty, used, full                │
   └─────────────────────────────────────────────┘
                        │
                        ▼
3. BLOCKS (8 to 512 bytes)
   ┌─────────────────────────────────────────────┐
   │                  BLOCK                       │
   │  • Actual memory for Python objects         │
   │  • Size rounded up to next 8-byte multiple  │
   │  • Free blocks form a linked list           │
   └─────────────────────────────────────────────┘

SIZE CLASSES (64 total):
──────────────────────────
Index 0:   8 bytes   (1-8 byte requests)
Index 1:  16 bytes   (9-16 byte requests)
Index 2:  24 bytes   (17-24 byte requests)
...
Index 63: 512 bytes  (505-512 byte requests)

Objects > 512 bytes → Use malloc directly (bypass PyMalloc)
""")


def demo_size_classes():
    """Show how objects are assigned to size classes."""
    
    print("\n" + "=" * 60)
    print("SIZE CLASSES AND OBJECT ALLOCATION")
    print("=" * 60)
    
    # Show sizes of common objects
    objects = [
        ("Empty tuple", ()),
        ("Empty list", []),
        ("Empty dict", {}),
        ("Empty set", set()),
        ("Integer 0", 0),
        ("Integer 1000", 1000),
        ("Float 0.0", 0.0),
        ("Empty string", ""),
        ("'hello'", "hello"),
        ("None", None),
        ("True", True),
    ]
    
    print("Object Sizes and Size Classes:")
    print("-" * 50)
    
    for name, obj in objects:
        size = sys.getsizeof(obj)
        # Size class is (size - 1) // 8
        if size <= 512:
            size_class = (size - 1) // 8
            pool_block_size = (size_class + 1) * 8
            print(f"{name:20} : {size:4} bytes → "
                  f"size class {size_class:2} ({pool_block_size} byte blocks)")
        else:
            print(f"{name:20} : {size:4} bytes → malloc (> 512)")


def demo_memory_allocation_flow():
    """Show how memory allocation works."""
    
    print("\n" + "=" * 60)
    print("MEMORY ALLOCATION FLOW")
    print("=" * 60)
    
    print("""
When Python needs memory for a new object:

ALLOCATION FLOW:
────────────────
1. Determine size needed
   │
   ├─→ Size > 512 bytes?
   │      YES → Use malloc() directly
   │      NO  → Use PyMalloc (continue below)
   │
2. Calculate size class index
   │   index = (size - 1) / 8
   │
3. Find a pool for this size class
   │   └─→ Check "usedpools" list for this size
   │       ├─→ Pool found? Use it
   │       └─→ No pool? Get one from arena
   │
4. Allocate block from pool
   │   └─→ Return pointer to block
   │
└─→ Return memory to Python

DEALLOCATION FLOW:
──────────────────
1. Determine if memory from PyMalloc
   │   (Check if address within arena bounds)
   │
2. Find the pool containing this block
   │
3. Return block to pool's free list
   │
4. Update pool state
   │   ├─→ Full → Used (now has free space)
   │   └─→ Used → Empty (if all blocks free)
   │
5. If pool empty, may return to arena
   │
└─→ Arena with all empty pools may be freed to OS
""")


def demo_memory_overhead():
    """Show memory overhead in Python."""
    
    print("\n" + "=" * 60)
    print("MEMORY OVERHEAD")
    print("=" * 60)
    
    print("Python objects have overhead due to:")
    print("-" * 40)
    
    print("""
OBJECT HEADER (every Python object):
────────────────────────────────────
• Reference count (Py_ssize_t): 8 bytes
• Type pointer (PyTypeObject*): 8 bytes
• Total header overhead: 16 bytes minimum

CONTAINER OVERHEAD:
───────────────────
""")
    
    # Show actual overhead
    import sys
    
    # Integer overhead
    print(f"Integer 0:        {sys.getsizeof(0):4} bytes "
          f"(28 bytes for small int)")
    print(f"Integer 10**100:  {sys.getsizeof(10**100):4} bytes "
          f"(varies with magnitude)")
    
    # List overhead
    empty_list = []
    print(f"\nEmpty list:       {sys.getsizeof(empty_list):4} bytes")
    list_1 = [1]
    print(f"List with 1 item: {sys.getsizeof(list_1):4} bytes "
          f"(+8 bytes per slot)")
    
    # Dict overhead
    empty_dict = {}
    print(f"\nEmpty dict:       {sys.getsizeof(empty_dict):4} bytes")
    dict_1 = {"a": 1}
    print(f"Dict with 1 item: {sys.getsizeof(dict_1):4} bytes")


def demo_memory_not_returned():
    """Explain why Python doesn't return memory to OS."""
    
    print("\n" + "=" * 60)
    print("WHY PYTHON DOESN'T RETURN MEMORY TO OS")
    print("=" * 60)
    
    print("""
KEY INSIGHT: Python rarely returns memory to the operating system!

REASONS:
────────
1. FRAGMENTATION
   • Arenas contain 64 pools of different size classes
   • One allocated block keeps entire arena alive
   • Arena freed ONLY when ALL pools are empty

2. PERFORMANCE
   • Getting memory from OS is slow
   • Keeping memory allows fast reallocation
   • Python assumes you'll use similar memory again

3. POOL REUSE
   • Empty pools are reused within arenas
   • Memory is recycled within Python
   • Reduces OS calls

VISUALIZATION:
──────────────
Arena with fragmentation:
┌────────────────────────────────────────┐
│ [USED] [FREE] [USED] [FREE] [USED]    │  ← Can't free arena
│  obj1    ∅     obj2    ∅     obj3     │    even if 60% free
└────────────────────────────────────────┘

Arena completely free:
┌────────────────────────────────────────┐
│ [FREE] [FREE] [FREE] [FREE] [FREE]    │  ← CAN free to OS
│   ∅      ∅      ∅      ∅      ∅       │    (all pools empty)
└────────────────────────────────────────┘

IMPLICATION:
────────────
• Python process memory tends to grow to "high water mark"
• Long-running processes may use more memory than expected
• Use multiprocessing for memory-intensive tasks
""")


def demo_pymalloc_facts():
    """Key facts about PyMalloc."""
    
    print("\n" + "=" * 60)
    print("KEY FACTS ABOUT PYMALLOC")
    print("=" * 60)
    
    print("""
📌 FACTS TO REMEMBER:

1. STRUCTURE
   • Arena: 256 KB (from OS)
   • Pool: 4 KB (one memory page)
   • Block: 8-512 bytes (actual allocation)

2. SIZE HANDLING
   • Objects ≤ 512 bytes: Use PyMalloc
   • Objects > 512 bytes: Use system malloc
   • Block sizes: multiples of 8 bytes

3. EFFICIENCY
   • Same-sized objects in same pool (cache-friendly)
   • Free blocks form linked list (O(1) allocation)
   • No external fragmentation within pools

4. MEMORY RETURN
   • Memory rarely returned to OS
   • Arena freed only when completely empty
   • Memory recycled within Python

5. DEBUGGING
   • PYTHONMALLOC=debug enables debug allocator
   • PYTHONMALLOC=malloc forces system malloc
   • tracemalloc module for tracking allocations

6. PYTHON 3.11+ IMPROVEMENTS
   • More efficient memory usage
   • Better arena management
   • Improved for small objects

7. GC INTERACTION
   • PyMalloc manages raw memory
   • Garbage collector manages object lifecycle
   • Reference counting + cyclic GC work above PyMalloc
""")


if __name__ == "__main__":
    demo_memory_hierarchy()
    demo_pymalloc_structure()
    demo_size_classes()
    demo_memory_allocation_flow()
    demo_memory_overhead()
    demo_memory_not_returned()
    demo_pymalloc_facts()
