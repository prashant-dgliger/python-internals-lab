"""
Bytecode and Disassembly
========================

Python compiles source code to bytecode, which runs on the Python VM.
The dis module lets you inspect this bytecode.

Understanding bytecode helps you:
- Optimize performance-critical code
- Understand how Python works internally
- Debug complex issues
"""

import dis
import sys


def demo_basic_disassembly():
    """Demonstrate basic bytecode disassembly."""
    
    print("Basic Disassembly:")
    print("=" * 40)
    
    def simple_add(a, b):
        return a + b
    
    print("Function: simple_add(a, b) -> a + b")
    print("\nBytecode:")
    dis.dis(simple_add)


def demo_loop_bytecode():
    """Show bytecode for loop constructs."""
    
    print("\n\nLoop Bytecode:")
    print("=" * 40)
    
    def sum_range(n):
        total = 0
        for i in range(n):
            total += i
        return total
    
    print("Function: sum with for loop")
    dis.dis(sum_range)


def demo_comprehension_vs_loop():
    """Compare bytecode of comprehension vs explicit loop."""
    
    print("\n\nComprehension vs Loop:")
    print("=" * 40)
    
    def with_loop():
        result = []
        for i in range(10):
            result.append(i * 2)
        return result
    
    def with_comprehension():
        return [i * 2 for i in range(10)]
    
    print("Explicit loop:")
    dis.dis(with_loop)
    
    print("\nList comprehension:")
    dis.dis(with_comprehension)


def demo_code_objects():
    """Explore code objects which contain bytecode."""
    
    print("\n\nCode Objects:")
    print("=" * 40)
    
    def example_function(x, y, z=10):
        """Example docstring."""
        local_var = x + y
        return local_var * z
    
    code = example_function.__code__
    
    print(f"Function name: {code.co_name}")
    print(f"Argument count: {code.co_argcount}")
    print(f"Local variables: {code.co_varnames}")
    print(f"Constants: {code.co_consts}")
    print(f"Number of locals: {code.co_nlocals}")
    print(f"Stack size: {code.co_stacksize}")
    print(f"Bytecode (raw): {code.co_code[:20]}...")
    
    # Python version-specific attributes
    if sys.version_info >= (3, 8):
        print(f"Positional-only params: {code.co_posonlyargcount}")


def demo_instruction_details():
    """Get detailed instruction information."""
    
    print("\n\nInstruction Details:")
    print("=" * 40)
    
    def calculate(x):
        return x * 2 + 1
    
    print("Function: calculate(x) -> x * 2 + 1")
    print("\nDetailed instructions:")
    
    for instruction in dis.get_instructions(calculate):
        print(f"  {instruction.offset:4d} {instruction.opname:20s} "
              f"{instruction.argrepr}")


def demo_compare_operations():
    """Compare bytecode of different but equivalent operations."""
    
    print("\n\nComparing Operations:")
    print("=" * 40)
    
    # String concatenation methods
    def concat_plus():
        a = "Hello"
        b = "World"
        return a + " " + b
    
    def concat_format():
        a = "Hello"
        b = "World"
        return f"{a} {b}"
    
    def concat_join():
        a = "Hello"
        b = "World"
        return " ".join([a, b])
    
    print("Plus concatenation:")
    dis.dis(concat_plus)
    
    print("\nF-string format:")
    dis.dis(concat_format)
    
    print("\nJoin method:")
    dis.dis(concat_join)


def demo_optimization():
    """Show bytecode optimization examples."""
    
    print("\n\nBytecode Optimization:")
    print("=" * 40)
    
    # Constant folding
    def constant_folding():
        return 2 * 3 * 4  # Computed at compile time
    
    print("Constant folding (2 * 3 * 4):")
    dis.dis(constant_folding)
    print("Notice: The multiplication is done at compile time!")
    
    # Peephole optimization
    def peephole_example():
        x = 1
        if x:
            return True
        return False
    
    print("\nPeephole optimization:")
    dis.dis(peephole_example)


if __name__ == "__main__":
    demo_basic_disassembly()
    demo_loop_bytecode()
    demo_comprehension_vs_loop()
    demo_code_objects()
    demo_instruction_details()
    demo_compare_operations()
    demo_optimization()
