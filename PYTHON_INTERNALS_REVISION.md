# Python Internals - Complete Revision Guide 🐍

This comprehensive guide answers 25 essential questions about Python internals.
Each question includes a detailed answer, key facts to memorize, and references to example scripts.

---

## Table of Contents

1. [Compilation Pipeline](#q1-compilation-pipeline)
2. [Bytecode Instructions](#q2-bytecode-instructions)
3. [Inspecting Bytecode](#q3-inspecting-bytecode)
4. [Code Objects](#q4-code-objects)
5. [Frame Objects & Execution Stack](#q5-frame-objects--execution-stack)
6. [Global Interpreter Lock (GIL)](#q6-global-interpreter-lock-gil)
7. [Integer Implementation & Small Integer Caching](#q7-integer-implementation--small-integer-caching)
8. [String Interning](#q8-string-interning)
9. [Virtual Environments](#q9-virtual-environments)
10. [PyMalloc Memory Segments](#q10-pymalloc-memory-segments)
11. [Garbage Collection](#q11-garbage-collection)
12. [Manual Garbage Collection](#q12-manual-garbage-collection)
13. [Memory Freeing to OS](#q13-memory-freeing-to-os)
14. [Inheritance vs Composition vs Aggregation](#q14-inheritance-vs-composition-vs-aggregation)
15. [Descriptors & classmethod](#q15-descriptors--classmethod)
16. [Closures](#q16-closures)
17. [Decorators With/Without Arguments](#q17-decorators-withwithout-arguments)
18. [Lambda vs Normal Functions](#q18-lambda-vs-normal-functions)
19. [Multithreading in Python](#q19-multithreading-in-python)
20. [CPU-bound vs I/O-bound Tasks](#q20-cpu-bound-vs-io-bound-tasks)
21. [Multiprocessing Bypassing GIL](#q21-multiprocessing-bypassing-gil)
22. [Shared Memory & Serialization](#q22-shared-memory--serialization)
23. [Asyncio Event Loop](#q23-asyncio-event-loop)
24. [Memory Leaks](#q24-memory-leaks)
25. [Dict, List, Tuple Differences](#q25-dict-list-tuple-differences)

---

## Q1: Compilation Pipeline

### Question
What is the compilation pipeline in Python? How does Python code become bytecode?

### Answer

Python is an **interpreted language with a compilation step**. Your code goes through several stages before execution:

```
Source Code (.py)
       ↓
    LEXER (Tokenizer)
       ↓
    Tokens
       ↓
    PARSER
       ↓
    AST (Abstract Syntax Tree)
       ↓
    CFG (Control Flow Graph)
       ↓
    COMPILER
       ↓
    Code Object (bytecode)
       ↓
    PVM (Python Virtual Machine)
       ↓
    Execution
```

**Stages explained:**

1. **Lexer/Tokenizer**: Breaks source code into tokens (keywords, identifiers, operators)
2. **Parser**: Builds an Abstract Syntax Tree (AST) representing code structure
3. **Compiler**: Transforms AST into bytecode instructions in a code object
4. **PVM**: Executes bytecode instruction by instruction

### 📌 Facts to Memorize

| Fact | Detail |
|------|--------|
| **Compilation happens** | Every time module is imported (unless .pyc exists) |
| **AST module** | `import ast; ast.parse(code)` |
| **Tokens** | `import tokenize` to see tokens |
| **.pyc files** | Cached bytecode in `__pycache__/` |
| **Bytecode is** | Platform-independent, version-specific |
| **PVM** | Stack-based virtual machine |

### 📂 Reference Script
→ `09_compilation_pipeline/01_compilation_pipeline.py`

---

## Q2: Bytecode Instructions

### Question
What are bytecode instructions in Python?

### Answer

**Bytecode** is the low-level, platform-independent representation of Python code. Each instruction is a simple operation that the Python Virtual Machine (PVM) can execute.

**Common bytecode instructions:**

| Instruction | Description |
|-------------|-------------|
| `LOAD_CONST` | Push a constant onto the stack |
| `LOAD_FAST` | Load local variable |
| `LOAD_GLOBAL` | Load global variable |
| `STORE_FAST` | Store in local variable |
| `BINARY_ADD` | Pop two, add, push result |
| `CALL_FUNCTION` | Call a function |
| `RETURN_VALUE` | Return from function |
| `POP_JUMP_IF_FALSE` | Conditional jump |
| `FOR_ITER` | Get next from iterator |

**Example:**
```python
def add(a, b):
    return a + b
```

Bytecode:
```
LOAD_FAST    0 (a)
LOAD_FAST    1 (b)
BINARY_ADD
RETURN_VALUE
```

### 📌 Facts to Memorize

| Fact | Detail |
|------|--------|
| **Stack-based** | PVM uses operand stack |
| **Instruction size** | 2 bytes (opcode + argument) |
| **~170 opcodes** | Python has ~170 bytecode instructions |
| **LOAD pushes** | Values onto the stack |
| **STORE pops** | Values from the stack |
| **BINARY_* ops** | Pop 2 operands, push 1 result |

### 📂 Reference Script
→ `03_bytecode/01_disassembly.py`

---

## Q3: Inspecting Bytecode

### Question
How do you inspect bytecode in Python?

### Answer

Use the **`dis` module** (disassembler) to inspect bytecode:

```python
import dis

def example(x):
    return x * 2

# Disassemble the function
dis.dis(example)

# Get bytecode object
bytecode = dis.Bytecode(example)
for instruction in bytecode:
    print(instruction.opname, instruction.argrepr)
```

**Output format:**
```
  Line  Offset  Opcode            Arg     ArgRepr
  2     0       LOAD_FAST         0       (x)
        2       LOAD_CONST        1       (2)
        4       BINARY_MULTIPLY
        6       RETURN_VALUE
```

### 📌 Facts to Memorize

| Fact | Detail |
|------|--------|
| **dis.dis()** | Disassemble function/class/module |
| **dis.Bytecode()** | Get iterable of instructions |
| **Instruction attrs** | `opname`, `arg`, `argrepr`, `offset` |
| **dis.show_code()** | Show code object info |
| **sys.settrace()** | Trace execution (debugging) |

### 📂 Reference Script
→ `03_bytecode/01_disassembly.py`

---

## Q4: Code Objects

### Question
What are code objects in Python?

### Answer

A **code object** contains the compiled bytecode and metadata for a block of code (function, class, module).

**Access via:**
```python
def example(a, b):
    c = a + b
    return c

code = example.__code__
```

**Key attributes:**

| Attribute | Description |
|-----------|-------------|
| `co_code` | Raw bytecode bytes |
| `co_consts` | Constants used (numbers, strings, None) |
| `co_names` | Names (global variables, attributes) |
| `co_varnames` | Local variable names |
| `co_argcount` | Number of positional arguments |
| `co_filename` | Source file name |
| `co_firstlineno` | First line number in source |
| `co_stacksize` | Required stack size |
| `co_flags` | Flags (generator, coroutine, etc.) |

### 📌 Facts to Memorize

| Fact | Detail |
|------|--------|
| **Immutable** | Code objects cannot be modified |
| **Compiled once** | Reused on every call |
| **Contains** | Bytecode, constants, variable names |
| **Access via** | `function.__code__` |
| **co_varnames** | Parameters + local variables |
| **co_freevars** | Closure variables |

### 📂 Reference Script
→ `03_bytecode/01_disassembly.py`

---

## Q5: Frame Objects & Execution Stack

### Question
What are frame objects and how does the execution stack work?

### Answer

A **frame object** represents a single execution context (one function call). Frames are stacked as functions call each other.

```
┌─────────────────────┐
│   main() Frame      │  ← f_back = None
├─────────────────────┤
│   foo() Frame       │  ← f_back = main frame
├─────────────────────┤
│   bar() Frame       │  ← f_back = foo frame (current)
└─────────────────────┘
```

**Access current frame:**
```python
import sys

def example():
    frame = sys._getframe()  # Current frame
    print(frame.f_code.co_name)  # 'example'
    print(frame.f_lineno)  # Current line number
    print(frame.f_locals)  # Local variables dict
    print(frame.f_back)  # Caller's frame
```

**Key frame attributes:**

| Attribute | Description |
|-----------|-------------|
| `f_code` | Code object being executed |
| `f_locals` | Local variables dictionary |
| `f_globals` | Global variables dictionary |
| `f_back` | Previous (caller's) frame |
| `f_lineno` | Current line number |
| `f_lasti` | Last executed instruction index |

### 📌 Facts to Memorize

| Fact | Detail |
|------|--------|
| **One per call** | Each function call creates a frame |
| **Stack grows** | Down with each nested call |
| **f_back** | Links to caller's frame |
| **f_locals** | Dictionary of local variables |
| **sys._getframe()** | Get current/caller frame |
| **inspect.currentframe()** | Same, more readable |

### 📂 Reference Script
→ `09_compilation_pipeline/02_frame_objects.py`

---

## Q6: Global Interpreter Lock (GIL)

### Question
What is the GIL and why does Python need it?

### Answer

The **Global Interpreter Lock (GIL)** is a mutex that allows only **one thread to execute Python bytecode at a time**, even on multi-core CPUs.

**Why Python needs it:**

1. **Reference counting safety**: CPython uses reference counting for memory management. Without GIL, two threads could modify reference counts simultaneously, causing corruption.

2. **C extension safety**: Many C extensions aren't thread-safe. GIL provides simple safety.

3. **Simplicity**: Makes single-threaded code faster and simpler to write.

```
Thread 1: ACQUIRE GIL → Execute bytecode → RELEASE GIL
Thread 2: ----wait---- → ACQUIRE GIL → Execute bytecode → RELEASE GIL
```

**GIL release points:**
- I/O operations (file, network)
- `time.sleep()`
- Explicit release in C extensions
- Every 5ms (check interval in Python 3.2+)

### 📌 Facts to Memorize

| Fact | Detail |
|------|--------|
| **CPython only** | Jython, IronPython don't have GIL |
| **One thread** | Executes Python bytecode at a time |
| **Reference counting** | Main reason for GIL |
| **I/O releases GIL** | Threads can run during I/O |
| **5ms interval** | GIL released periodically |
| **Workaround** | Use multiprocessing |

### 📂 Reference Script
→ `07_gil_and_concurrency/01_gil.py`

---

## Q7: Integer Implementation & Small Integer Caching

### Question
How are integers implemented? What is small integer caching?

### Answer

**Integer Implementation:**
Python integers are arbitrary-precision (no fixed size limit). Internally:
- Small integers: Direct C long
- Large integers: Array of "digits" (typically 30-bit chunks)

**Small Integer Caching:**
Python pre-creates and caches integers from **-5 to 256**. Any reference to these numbers points to the same object.

```python
a = 100
b = 100
print(a is b)  # True - same object!

a = 1000
b = 1000
print(a is b)  # False - different objects
```

**Why -5 to 256?**
- These are most commonly used integers
- Saves memory (one object vs many)
- Speeds up comparisons

### 📌 Facts to Memorize

| Fact | Detail |
|------|--------|
| **Cache range** | -5 to 256 (inclusive) |
| **Same object** | `a = 5; b = 5` → `a is b` is True |
| **Outside range** | New object created each time |
| **sys.getsizeof(0)** | ~28 bytes (Python object overhead) |
| **Arbitrary precision** | Python ints have no max size |
| **Use `==`** | Never `is` for number comparison |

### 📂 Reference Script
→ `01_memory_management/01_reference_counting.py`

---

## Q8: String Interning

### Question
What is string interning in Python?

### Answer

**String interning** is an optimization where Python maintains a pool of unique string objects. Identical strings can reference the same object.

**Automatically interned:**
- String literals (at compile time)
- Identifier-like strings (letters, digits, underscore)
- Single characters
- Dictionary keys

```python
a = "hello"
b = "hello"
print(a is b)  # True - interned!

# Manual interning
import sys
s1 = sys.intern("hello world!")
s2 = sys.intern("hello world!")
print(s1 is s2)  # True
```

**Benefits:**
- Memory savings (one copy vs many)
- Fast comparison (pointer vs value comparison)
- Faster dictionary lookups

### 📌 Facts to Memorize

| Fact | Detail |
|------|--------|
| **sys.intern()** | Manually intern a string |
| **Auto-interned** | Identifier-like strings |
| **Not interned** | Strings with spaces (usually) |
| **Benefits** | Memory savings, fast `is` comparison |
| **Warning** | Don't rely on auto-interning! |
| **Always use** | `==` for string comparison |

### 📂 Reference Script
→ `01_memory_management/05_string_interning.py`

---

## Q9: Virtual Environments

### Question
What are virtual environments and how do they work internally?

### Answer

**Virtual environments** provide isolated Python environments with their own packages, independent of system Python.

**How it works:**

1. **Directory structure:**
```
myenv/
├── bin/ (or Scripts/ on Windows)
│   ├── python → symlink to system python
│   ├── pip
│   └── activate
├── lib/
│   └── pythonX.Y/
│       └── site-packages/  ← packages installed here
├── include/
└── pyvenv.cfg
```

2. **Activation changes:**
- Prepends `myenv/bin` to `$PATH`
- Sets `VIRTUAL_ENV` environment variable
- Modifies `sys.prefix` and `sys.exec_prefix`

3. **sys.prefix mechanism:**
```python
import sys
print(sys.prefix)       # Points to venv directory
print(sys.base_prefix)  # Points to system Python
```

### 📌 Facts to Memorize

| Fact | Detail |
|------|--------|
| **Create** | `python -m venv myenv` |
| **Activate** | `source myenv/bin/activate` |
| **sys.prefix** | Changes to venv directory |
| **sys.base_prefix** | Always system Python |
| **Detection** | `sys.prefix != sys.base_prefix` |
| **site-packages** | Inside venv, isolated from system |

### 📂 Reference Script
→ `10_virtual_environments/01_virtual_environments.py`

---

## Q10: PyMalloc Memory Segments

### Question
What is PyMalloc? What are arenas, pools, and blocks?

### Answer

**PyMalloc** is Python's custom memory allocator, optimized for small objects (<= 512 bytes).

**Three-level hierarchy:**

```
┌────────────────────────────────────────────────────┐
│                    ARENA (256 KB)                   │
│  ┌────────────┐ ┌────────────┐ ┌────────────┐      │
│  │   POOL     │ │   POOL     │ │   POOL     │ ...  │
│  │  (4 KB)    │ │  (4 KB)    │ │  (4 KB)    │      │
│  │ ┌──┬──┬──┐ │ │            │ │            │      │
│  │ │B │B │B │ │ │            │ │            │      │
│  │ └──┴──┴──┘ │ │            │ │            │      │
│  └────────────┘ └────────────┘ └────────────┘      │
└────────────────────────────────────────────────────┘
```

| Level | Size | Purpose |
|-------|------|---------|
| **Arena** | 256 KB | Container for pools, requested from OS |
| **Pool** | 4 KB | Same-size blocks, fixed size class |
| **Block** | 8-512 bytes | Single small object allocation |

**Size classes:** 8, 16, 24, 32, ... 512 bytes (multiples of 8)

### 📌 Facts to Memorize

| Fact | Detail |
|------|--------|
| **Arena size** | 256 KB |
| **Pool size** | 4 KB (system page) |
| **Block sizes** | 8 to 512 bytes |
| **Size class** | Multiples of 8 bytes |
| **>512 bytes** | Direct malloc() |
| **Benefits** | Reduced fragmentation, fast allocation |

### 📂 Reference Script
→ `01_memory_management/03_pymalloc.py`

---

## Q11: Garbage Collection

### Question
How does garbage collection work in Python?

### Answer

Python uses **two mechanisms** for memory management:

**1. Reference Counting (Primary):**
- Every object has a reference count
- Incremented when referenced, decremented when dereferenced
- Object deleted when count reaches 0
- Immediate cleanup, but can't handle cycles

**2. Generational Garbage Collection (Secondary):**
- Handles circular references
- Three generations: 0 (youngest), 1, 2 (oldest)
- Objects that survive collections are promoted
- Generation 0 collected most frequently

```
Gen 0: [new, new, new] → Collect frequently
Gen 1: [survived]      → Collect less often  
Gen 2: [old, old]      → Collect rarely
```

**Why generations?**
Most objects die young (generational hypothesis). Checking old objects repeatedly is wasteful.

### 📌 Facts to Memorize

| Fact | Detail |
|------|--------|
| **Primary** | Reference counting |
| **Secondary** | Generational GC |
| **Generations** | 3 (0, 1, 2) |
| **sys.getrefcount()** | Get reference count |
| **gc.get_threshold()** | Returns (700, 10, 10) default |
| **Cycles** | Only GC can collect cycles |

### 📂 Reference Script
→ `01_memory_management/02_garbage_collection.py`

---

## Q12: Manual Garbage Collection

### Question
How do you manually trigger garbage collection?

### Answer

Use the **`gc` module** to control garbage collection:

```python
import gc

# Force a collection of all generations
gc.collect()

# Collect specific generation
gc.collect(0)  # Generation 0 only
gc.collect(1)  # Generations 0 and 1
gc.collect(2)  # All generations (same as gc.collect())

# Disable/enable automatic GC
gc.disable()  # Stop automatic collection
gc.enable()   # Resume automatic collection

# Check if enabled
gc.isenabled()  # True/False

# Get/set thresholds
gc.get_threshold()  # (700, 10, 10)
gc.set_threshold(1000, 15, 15)

# Find uncollectable objects
gc.garbage  # List of uncollectable objects
```

### 📌 Facts to Memorize

| Fact | Detail |
|------|--------|
| **gc.collect()** | Force garbage collection |
| **gc.collect(n)** | Collect generations 0 to n |
| **gc.disable()** | Stop automatic GC |
| **gc.enable()** | Resume automatic GC |
| **gc.get_threshold()** | Get collection thresholds |
| **gc.garbage** | Uncollectable objects list |

### 📂 Reference Script
→ `01_memory_management/02_garbage_collection.py`

---

## Q13: Memory Freeing to OS

### Question
Does Python free memory back to the operating system?

### Answer

**Short answer: Usually NOT immediately.**

Python has multiple memory management layers:

```
┌─────────────────────────────────────┐
│        Your Python Code             │
├─────────────────────────────────────┤
│        Object Allocator             │
├─────────────────────────────────────┤
│        PyMalloc (small objects)     │  ← May retain memory
├─────────────────────────────────────┤
│        C malloc / System            │  ← May retain memory
├─────────────────────────────────────┤
│        Operating System             │
└─────────────────────────────────────┘
```

**Why memory isn't freed immediately:**

1. **Arenas are retained**: Even if pools are empty, arena might be kept
2. **Fragmentation**: If any block in arena is used, arena stays
3. **C library caching**: malloc() may not return memory to OS
4. **Performance**: Reallocation is expensive

**When memory IS freed:**
- When entire arena is empty (all pools freed)
- Large allocations (>512 bytes) via malloc() may be freed

### 📌 Facts to Memorize

| Fact | Detail |
|------|--------|
| **Small objects** | Rarely returned to OS |
| **Large objects** | More likely freed |
| **Arena release** | Only when completely empty |
| **gc.collect()** | Doesn't guarantee OS release |
| **Process memory** | May stay high even after del |
| **Fresh interpreter** | Only way to guarantee release |

### 📂 Reference Script
→ `01_memory_management/03_pymalloc.py`

---

## Q14: Inheritance vs Composition vs Aggregation

### Question
What are the differences between inheritance, composition, and aggregation?

### Answer

**Inheritance (IS-A relationship):**
```python
class Animal:
    pass

class Dog(Animal):  # Dog IS-A Animal
    pass
```
- Child inherits all from parent
- Tight coupling
- Use for true "is-a" relationships

**Composition (HAS-A, owns):**
```python
class Engine:
    pass

class Car:
    def __init__(self):
        self.engine = Engine()  # Car HAS-A Engine (owns it)
```
- Container controls component's lifecycle
- Component dies when container dies
- Strong ownership

**Aggregation (HAS-A, uses):**
```python
class Driver:
    pass

class Car:
    def __init__(self, driver):
        self.driver = driver  # Car HAS-A Driver (doesn't own)
```
- Component exists independently
- Can be shared between containers
- Weak ownership

### 📌 Facts to Memorize

| Relationship | Type | Lifecycle | Coupling |
|--------------|------|-----------|----------|
| **Inheritance** | IS-A | Parent → Child | Tight |
| **Composition** | HAS-A (owns) | Container → Component | Medium |
| **Aggregation** | HAS-A (uses) | Independent | Loose |

| Fact | Detail |
|------|--------|
| **Favor** | Composition over inheritance |
| **Inheritance** | For true taxonomic relationships |
| **Composition** | For building complex from simple |
| **Aggregation** | For shared/external dependencies |

### 📂 Reference Script
→ `02_object_model/03_inheritance_composition.py`

---

## Q15: Descriptors & classmethod

### Question
What are descriptors? How does classmethod work?

### Answer

**Descriptors** are objects that define `__get__`, `__set__`, or `__delete__` methods. They control attribute access.

```python
class Descriptor:
    def __get__(self, obj, objtype=None):
        return "Getting value"
    
    def __set__(self, obj, value):
        print(f"Setting to {value}")

class MyClass:
    attr = Descriptor()  # Descriptor instance
```

**How @classmethod works (as a descriptor):**

```python
class classmethod:
    def __init__(self, func):
        self.func = func
    
    def __get__(self, obj, objtype=None):
        if objtype is None:
            objtype = type(obj)
        # Return bound method with class as first argument
        return lambda *args, **kwargs: self.func(objtype, *args, **kwargs)
```

**Types of descriptors:**
- **Data descriptor**: Has `__set__` and/or `__delete__`
- **Non-data descriptor**: Only has `__get__`
- Data descriptors take precedence over instance attributes

### 📌 Facts to Memorize

| Fact | Detail |
|------|--------|
| **Descriptor protocol** | `__get__`, `__set__`, `__delete__` |
| **Data descriptor** | Has `__set__` or `__delete__` |
| **Non-data descriptor** | Only `__get__` |
| **Lookup order** | Data desc → Instance dict → Non-data desc → Class |
| **property** | Is a data descriptor |
| **classmethod** | Is a non-data descriptor |
| **staticmethod** | Is a non-data descriptor |

### 📂 Reference Script
→ `02_object_model/02_descriptors.py`

---

## Q16: Closures

### Question
What are closures in Python?

### Answer

A **closure** is a function that remembers values from its enclosing scope, even after the outer function has finished executing.

```python
def outer(x):
    # x is in enclosing scope
    def inner(y):
        return x + y  # inner "closes over" x
    return inner

add_10 = outer(10)
print(add_10(5))  # 15 - x=10 is remembered!
```

**How to identify a closure:**
```python
print(add_10.__closure__)  # Not None → it's a closure
print(add_10.__closure__[0].cell_contents)  # 10
```

**Key concept - cells:**
- Free variables are stored in "cell" objects
- Cell references the actual value
- Shared between outer and inner function

### 📌 Facts to Memorize

| Fact | Detail |
|------|--------|
| **Closure** | Function + captured variables |
| **__closure__** | Tuple of cells (or None) |
| **cell_contents** | Access captured value |
| **Free variables** | `func.__code__.co_freevars` |
| **Late binding** | Closures capture variable, not value |
| **nonlocal** | Modify enclosing scope variable |

### 📂 Reference Script
→ `04_decorators_and_metaclasses/03_closures.py`

---

## Q17: Decorators With/Without Arguments

### Question
How do decorators work with and without arguments?

### Answer

**Decorator WITHOUT arguments:**
```python
def decorator(func):
    def wrapper(*args, **kwargs):
        print("Before")
        result = func(*args, **kwargs)
        print("After")
        return result
    return wrapper

@decorator
def greet():
    print("Hello")

# Equivalent to: greet = decorator(greet)
```

**Decorator WITH arguments:**
```python
def decorator_with_args(prefix):
    def decorator(func):
        def wrapper(*args, **kwargs):
            print(f"{prefix}: Before")
            result = func(*args, **kwargs)
            print(f"{prefix}: After")
            return result
        return wrapper
    return decorator

@decorator_with_args("LOG")
def greet():
    print("Hello")

# Equivalent to: greet = decorator_with_args("LOG")(greet)
```

**Key difference:**
- Without args: `@decorator` → `decorator(func)`
- With args: `@decorator(arg)` → `decorator(arg)(func)` (one extra layer!)

### 📌 Facts to Memorize

| Fact | Detail |
|------|--------|
| **Basic form** | `@dec` = `func = dec(func)` |
| **With args** | `@dec(x)` = `func = dec(x)(func)` |
| **Extra layer** | With args needs one more nested function |
| **functools.wraps** | Preserve original function metadata |
| **__name__, __doc__** | Lost without @wraps |
| **Class decorator** | Decorate classes, not just functions |

### 📂 Reference Script
→ `04_decorators_and_metaclasses/01_decorators.py`

---

## Q18: Lambda vs Normal Functions

### Question
What's the difference between lambda and normal functions?

### Answer

| Feature | Lambda | Normal Function |
|---------|--------|-----------------|
| **Syntax** | `lambda x: x+1` | `def f(x): return x+1` |
| **Name** | `<lambda>` | Given name |
| **Statements** | Expression only | Multiple statements |
| **Docstring** | Cannot have | Can have |
| **Annotations** | Cannot have | Can have |
| **Bytecode** | Same operations | Same operations |

**Same bytecode:**
```python
f = lambda x: x + 1
# Produces same bytecode as:
def f(x):
    return x + 1
```

**When to use lambda:**
- Simple, one-time use functions
- With `map()`, `filter()`, `sorted()`
- Callbacks

**When NOT to use lambda:**
- Complex logic
- Need documentation
- Reusable functions
- Debugging (no name!)

### 📌 Facts to Memorize

| Fact | Detail |
|------|--------|
| **Lambda** | Anonymous, single expression |
| **__name__** | `'<lambda>'` vs actual name |
| **Performance** | Identical (same bytecode) |
| **PEP 8** | Don't assign lambda to variable |
| **Limitation** | No statements, only expression |
| **Use case** | Short, throwaway functions |

### 📂 Reference Script
→ `04_decorators_and_metaclasses/04_lambda_vs_function.py`

---

## Q19: Multithreading in Python

### Question
How does multithreading work in Python?

### Answer

Python's **threading** module provides multithreading, but with the **GIL limitation**:

```python
import threading

def worker():
    print(f"Thread {threading.current_thread().name}")

threads = []
for i in range(5):
    t = threading.Thread(target=worker)
    threads.append(t)
    t.start()

for t in threads:
    t.join()
```

**Important concepts:**

| Concept | Description |
|---------|-------------|
| **GIL** | Only one thread executes Python at a time |
| **Context switch** | GIL released every 5ms |
| **I/O release** | GIL released during I/O operations |
| **Thread-safe** | Use locks for shared data |
| **Race condition** | Multiple threads accessing shared data |

**When threading helps:**
- I/O-bound tasks (file, network)
- Waiting for external resources

**When threading DOESN'T help:**
- CPU-bound tasks (computation)
- Use multiprocessing instead

### 📌 Facts to Memorize

| Fact | Detail |
|------|--------|
| **GIL limits** | Only one thread runs Python code |
| **Good for** | I/O-bound tasks |
| **Bad for** | CPU-bound tasks |
| **threading.Lock** | Protect shared resources |
| **Thread creation** | `threading.Thread(target=func)` |
| **Wait for completion** | `thread.join()` |

### 📂 Reference Script
→ `07_gil_and_concurrency/01_gil.py`

---

## Q20: CPU-bound vs I/O-bound Tasks

### Question
What's the difference between CPU-bound and I/O-bound tasks?

### Answer

**CPU-bound tasks:**
- Limited by CPU speed
- Heavy computation (math, data processing)
- Examples: image processing, encryption, ML training

```python
# CPU-bound example
def compute(n):
    total = 0
    for i in range(n):
        total += i * i
    return total
```

**I/O-bound tasks:**
- Limited by I/O speed
- Waiting for external resources
- Examples: file operations, network requests, database queries

```python
# I/O-bound example
def download(url):
    response = requests.get(url)  # Waiting for network
    return response.text
```

**Concurrency approach:**

| Task Type | Threading | Multiprocessing | Asyncio |
|-----------|-----------|-----------------|---------|
| **CPU-bound** | ❌ No benefit (GIL) | ✅ Best choice | ❌ No benefit |
| **I/O-bound** | ✅ Good | ⚠️ Overkill | ✅ Best choice |

### 📌 Facts to Memorize

| Fact | Detail |
|------|--------|
| **CPU-bound** | Computation-heavy |
| **I/O-bound** | Waiting-heavy |
| **CPU → multiprocessing** | Bypass GIL with processes |
| **I/O → threading/asyncio** | GIL released during wait |
| **Identify** | Profile your code |
| **time.sleep()** | I/O-bound (releases GIL) |

### 📂 Reference Script
→ `07_gil_and_concurrency/01_gil.py`

---

## Q21: Multiprocessing Bypassing GIL

### Question
How does multiprocessing bypass the GIL?

### Answer

**Each process has its own Python interpreter and GIL!**

```python
from multiprocessing import Process

def cpu_task():
    # This runs in separate process with its own GIL
    pass

# Create multiple processes
processes = []
for _ in range(4):
    p = Process(target=cpu_task)
    processes.append(p)
    p.start()

for p in processes:
    p.join()
```

**Why it works:**
- Each process = separate memory space
- Each process = separate Python interpreter
- Each process = its own GIL
- True parallelism on multiple CPUs

**Trade-offs:**

| Aspect | Threading | Multiprocessing |
|--------|-----------|-----------------|
| Memory | Shared | Separate (copied) |
| Start overhead | Low | High |
| Communication | Easy (shared vars) | Complex (IPC) |
| GIL | Limited by GIL | No GIL limitation |

### 📌 Facts to Memorize

| Fact | Detail |
|------|--------|
| **Separate memory** | Each process has own memory |
| **Own GIL** | Each process has its own GIL |
| **True parallel** | Can use multiple CPUs |
| **Higher overhead** | Process creation is expensive |
| **IPC needed** | Queue, Pipe for communication |
| **Pool** | `multiprocessing.Pool` for easy parallelism |

### 📂 Reference Script
→ `07_gil_and_concurrency/01_gil.py`

---

## Q22: Shared Memory & Serialization

### Question
How do you share memory between processes? What about serialization?

### Answer

**Shared Memory (multiprocessing):**

```python
from multiprocessing import Process, Value, Array

# Shared integer
counter = Value('i', 0)  # 'i' = integer

# Shared array
arr = Array('d', [1.0, 2.0, 3.0])  # 'd' = double

def worker(counter, arr):
    counter.value += 1
    arr[0] = 99.0
```

**Python 3.8+ SharedMemory:**
```python
from multiprocessing.shared_memory import SharedMemory
import numpy as np

# Create shared memory
shm = SharedMemory(create=True, size=1000)

# Access from another process
shm2 = SharedMemory(name=shm.name)
```

**Serialization (pickle):**
When passing data between processes, Python uses **pickle** to serialize objects.

```python
import pickle

data = {"key": "value"}
serialized = pickle.dumps(data)  # Convert to bytes
restored = pickle.loads(serialized)  # Convert back
```

**What CAN'T be pickled:**
- Lambda functions
- Open file handles
- Database connections
- Running threads

### 📌 Facts to Memorize

| Fact | Detail |
|------|--------|
| **Value** | Single shared value (int, float) |
| **Array** | Shared array of same type |
| **SharedMemory** | Raw shared memory (3.8+) |
| **pickle** | Serialization for IPC |
| **Can't pickle** | Lambdas, open files, connections |
| **Manager** | Share complex objects (dict, list) |

### 📂 Reference Script
→ `07_gil_and_concurrency/02_multiprocessing_shared_memory.py`

---

## Q23: Asyncio Event Loop

### Question
How does asyncio's event loop work internally?

### Answer

**The event loop** is the core of asyncio - it runs coroutines and manages I/O.

**How it works:**
```
┌────────────────────────────────────────┐
│           EVENT LOOP                    │
│  ┌─────────────────────────────────┐   │
│  │         Ready Queue              │   │
│  │  [coro1, coro2, coro3, ...]     │   │
│  └─────────────────────────────────┘   │
│                                         │
│  ┌─────────────────────────────────┐   │
│  │         I/O Selector             │   │
│  │  Waiting for: socket1, socket2   │   │
│  └─────────────────────────────────┘   │
└────────────────────────────────────────┘
```

**Loop cycle:**
1. Run all ready coroutines until they await
2. Check I/O selector for ready events
3. Add awakened coroutines to ready queue
4. Repeat

**Key components:**

| Component | Purpose |
|-----------|---------|
| **Coroutine** | Async function (`async def`) |
| **Task** | Wrapper for scheduled coroutine |
| **Future** | Result placeholder |
| **Selector** | OS-level I/O multiplexing |

```python
import asyncio

async def main():
    await asyncio.sleep(1)  # Non-blocking
    
asyncio.run(main())
```

### 📌 Facts to Memorize

| Fact | Detail |
|------|--------|
| **Single thread** | Event loop runs in one thread |
| **Non-blocking** | Never blocks the loop |
| **await** | Yields control to loop |
| **Task** | `asyncio.create_task()` |
| **Selector** | Uses OS I/O multiplexing |
| **asyncio.run()** | Create loop and run coroutine |

### 📂 Reference Script
→ `11_async/01_event_loop_internals.py`

---

## Q24: Memory Leaks

### Question
What causes memory leaks in Python and how to prevent them?

### Answer

**Common causes:**

**1. Circular References with __del__:**
```python
class Node:
    def __init__(self):
        self.ref = None
    def __del__(self):
        print("Deleted")  # GC can't collect with __del__!

a, b = Node(), Node()
a.ref = b
b.ref = a
del a, b  # Memory leaked!
```

**2. Caches/Global collections:**
```python
cache = {}
def process(key, data):
    cache[key] = data  # Never cleared!
```

**3. Unclosed resources:**
```python
files = []
for name in filenames:
    files.append(open(name))  # Never closed!
```

**4. Closures holding references:**
```python
def create_handler(large_data):
    def handler():  # Captures large_data!
        pass
    return handler
```

**Prevention:**
- Use `weakref` for caches
- Always close resources (use context managers)
- Break circular references
- Use `__slots__` for many instances
- Profile with `tracemalloc`

### 📌 Facts to Memorize

| Fact | Detail |
|------|--------|
| **Circular refs** | GC handles, but __del__ breaks it |
| **Global collections** | Clear or use weakref |
| **Resources** | Always close (use `with`) |
| **tracemalloc** | Built-in memory profiler |
| **objgraph** | Visualize object references |
| **gc.garbage** | Uncollectable objects |

### 📂 Reference Script
→ `01_memory_management/04_memory_leaks.py`

---

## Q25: Dict, List, Tuple Differences

### Question
What are the internal differences between dict, list, and tuple?

### Answer

**Internal structures:**

| Type | Structure | Characteristics |
|------|-----------|-----------------|
| **list** | Dynamic array | Over-allocates, stores pointers |
| **tuple** | Fixed array | Exact size, embedded in object |
| **dict** | Hash table | Sparse index + dense entries |

**List:**
- Dynamic array of pointers
- Over-allocates for O(1) amortized append
- Mutable

**Tuple:**
- Fixed-size array embedded in object
- No over-allocation (memory efficient)
- Immutable, hashable

**Dict (Python 3.7+):**
- Hash table with open addressing
- Two arrays: sparse index + dense entries
- Maintains insertion order
- O(1) average lookup

**Performance comparison:**

| Operation | List | Tuple | Dict |
|-----------|------|-------|------|
| Index `[i]` | O(1) | O(1) | N/A |
| Key `[key]` | N/A | N/A | O(1) |
| `in` check | O(n) | O(n) | O(1) |
| Append | O(1)* | N/A | O(1)* |
| Insert start | O(n) | N/A | O(1) |

### 📌 Facts to Memorize

| Type | Key Facts |
|------|-----------|
| **list** | Dynamic array, over-allocates, O(n) membership |
| **tuple** | Fixed, immutable, hashable, cached (small) |
| **dict** | Hash table, O(1) lookup, ordered (3.7+) |

| Use Case | Best Choice |
|----------|-------------|
| Mutable sequence | list |
| Immutable data | tuple |
| Fast lookup by key | dict |
| Membership testing | set/dict |

### 📂 Reference Script
→ `12_data_structures/01_dict_list_tuple.py`

---

## Quick Reference Card 📋

### Memory Management

| Topic | Key Points |
|-------|------------|
| **Reference Counting** | `sys.getrefcount()`, immediate cleanup |
| **Garbage Collection** | `gc.collect()`, 3 generations, cycles |
| **Integer Cache** | -5 to 256 |
| **String Interning** | `sys.intern()`, identifier-like auto |
| **PyMalloc** | Arena 256KB, Pool 4KB, Block 8-512B |

### Execution Model

| Topic | Key Points |
|-------|------------|
| **Compilation** | Lexer → Parser → AST → Bytecode |
| **Bytecode** | `dis.dis()`, stack-based |
| **Code Object** | `func.__code__`, contains bytecode |
| **Frame Object** | `sys._getframe()`, execution context |

### Concurrency

| Topic | Key Points |
|-------|------------|
| **GIL** | One thread executes Python at a time |
| **Threading** | Good for I/O, bad for CPU |
| **Multiprocessing** | Bypasses GIL, separate memory |
| **Asyncio** | Event loop, non-blocking I/O |

### OOP Internals

| Topic | Key Points |
|-------|------------|
| **Descriptors** | `__get__`, `__set__`, `__delete__` |
| **Closures** | `func.__closure__`, captures variables |
| **Decorators** | `@dec` = `func = dec(func)` |
| **Inheritance vs Composition** | IS-A vs HAS-A |

---

## Script Reference Index 📁

| Module | Scripts |
|--------|---------|
| `01_memory_management/` | `01_reference_counting.py`, `02_garbage_collection.py`, `03_pymalloc.py`, `04_memory_leaks.py`, `05_string_interning.py` |
| `02_object_model/` | `01_types_and_classes.py`, `02_descriptors.py`, `03_inheritance_composition.py` |
| `03_bytecode/` | `01_disassembly.py` |
| `04_decorators_and_metaclasses/` | `01_decorators.py`, `02_metaclasses.py`, `03_closures.py`, `04_lambda_vs_function.py` |
| `05_generators_and_iterators/` | `01_generators.py` |
| `06_context_managers/` | `01_context_managers.py` |
| `07_gil_and_concurrency/` | `01_gil.py`, `02_multiprocessing_shared_memory.py` |
| `08_introspection/` | `01_introspection.py` |
| `09_compilation_pipeline/` | `01_compilation_pipeline.py`, `02_frame_objects.py` |
| `10_virtual_environments/` | `01_virtual_environments.py` |
| `11_async/` | `01_event_loop_internals.py` |
| `12_data_structures/` | `01_dict_list_tuple.py` |

---

**Created for Python Internals Learning Lab** 🐍

Run any script to see detailed explanations and examples:
```bash
python 01_memory_management/01_reference_counting.py
```
