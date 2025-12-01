# Python Internals Lab 🐍

A hands-on learning environment for exploring Python's internal mechanisms. Each module contains runnable examples with detailed explanations.

## 📚 Topics Covered

### 1. Memory Management (`01_memory_management/`)
- **Reference Counting**: How Python tracks object references
- **Garbage Collection**: Cyclic garbage collection and the `gc` module
- **Integer Caching**: Small integer optimization
- **Weak References**: References that don't prevent garbage collection

### 2. Object Model (`02_object_model/`)
- **Types and Classes**: Everything is an object in Python
- **Descriptors**: The mechanism behind properties and methods
- **`__dict__` and `__slots__`**: Instance attribute storage

### 3. Bytecode (`03_bytecode/`)
- **Disassembly**: Using the `dis` module to inspect bytecode
- **Code Objects**: Understanding `__code__` attributes
- **Bytecode Optimization**: How Python optimizes at compile time

### 4. Decorators and Metaclasses (`04_decorators_and_metaclasses/`)
- **Decorators**: Function and class decorators in depth
- **Metaclasses**: Classes that create classes
- **`type()` as a class factory**: Dynamic class creation

### 5. Generators and Iterators (`05_generators_and_iterators/`)
- **Iterator Protocol**: `__iter__` and `__next__`
- **Generator Functions**: Using `yield`
- **Generator Expressions**: Memory-efficient iteration
- **`yield from`**: Delegating to sub-generators

### 6. Context Managers (`06_context_managers/`)
- **Context Manager Protocol**: `__enter__` and `__exit__`
- **`@contextmanager` decorator**: Creating context managers with generators
- **Exception Handling**: Proper cleanup and exception suppression

### 7. GIL and Concurrency (`07_gil_and_concurrency/`)
- **The Global Interpreter Lock**: What it is and why it exists
- **Threading vs Multiprocessing**: When to use each
- **Thread Safety**: Locks and synchronization
- **`concurrent.futures`**: High-level parallel execution

### 8. Introspection (`08_introspection/`)
- **Basic Introspection**: `type()`, `dir()`, `vars()`
- **The `inspect` Module**: Signatures, source code, frames
- **Dynamic Creation**: Creating functions and classes at runtime

## 🚀 Getting Started

### Prerequisites
- Python 3.8 or higher
- No external dependencies required

### Running Examples

Each file is self-contained and can be run directly:

```bash
# Run a specific example
python 01_memory_management/01_reference_counting.py

# Or run from the project root
python -m 01_memory_management.01_reference_counting
```

### Recommended Learning Path

1. Start with **Memory Management** to understand how Python handles objects
2. Move to **Object Model** to see how everything is an object
3. Explore **Bytecode** to see what Python does with your code
4. Learn **Decorators and Metaclasses** for metaprogramming
5. Master **Generators** for efficient iteration
6. Understand **Context Managers** for resource management
7. Study the **GIL** for concurrency understanding
8. Use **Introspection** to examine any Python object

## 📖 How to Use This Lab

### Interactive Exploration

Each example includes:
- Detailed docstrings explaining concepts
- Runnable demo functions
- Console output showing results

```python
# Example from 01_reference_counting.py
import sys

my_list = [1, 2, 3]
print(f"Reference count: {sys.getrefcount(my_list)}")
```

### Experimentation Tips

1. **Modify and re-run**: Change values and see what happens
2. **Add print statements**: Trace execution flow
3. **Use the debugger**: Step through code to understand behavior
4. **Try in REPL**: Copy snippets to Python REPL for quick testing

## 🔧 Development Setup

```bash
# Clone or navigate to the project
cd python-internals-lab

# Create virtual environment (optional but recommended)
python -m venv venv
source venv/bin/activate  # On macOS/Linux
# or
.\venv\Scripts\activate  # On Windows

# No dependencies to install - all examples use standard library
```

## 📝 Project Structure

```
python-internals-lab/
├── 01_memory_management/
│   ├── 01_reference_counting.py
│   └── 02_garbage_collection.py
├── 02_object_model/
│   ├── 01_types_and_classes.py
│   └── 02_descriptors.py
├── 03_bytecode/
│   └── 01_disassembly.py
├── 04_decorators_and_metaclasses/
│   ├── 01_decorators.py
│   └── 02_metaclasses.py
├── 05_generators_and_iterators/
│   └── 01_generators.py
├── 06_context_managers/
│   └── 01_context_managers.py
├── 07_gil_and_concurrency/
│   └── 01_gil.py
├── 08_introspection/
│   └── 01_introspection.py
└── README.md
```

## 🎯 Learning Goals

After completing this lab, you should understand:

- ✅ How Python manages memory and garbage collection
- ✅ The relationship between objects, types, and metaclasses
- ✅ What happens when Python executes your code (bytecode)
- ✅ How decorators transform functions and classes
- ✅ Why generators are memory-efficient
- ✅ How context managers ensure proper cleanup
- ✅ The implications of the GIL for concurrent programming
- ✅ How to introspect any Python object at runtime

## 📚 Additional Resources

- [Python Data Model](https://docs.python.org/3/reference/datamodel.html)
- [dis — Disassembler for Python bytecode](https://docs.python.org/3/library/dis.html)
- [gc — Garbage Collector interface](https://docs.python.org/3/library/gc.html)
- [inspect — Inspect live objects](https://docs.python.org/3/library/inspect.html)

## License

MIT License - Feel free to use, modify, and share!
