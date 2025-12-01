"""
Frame Objects and Execution Stack
==================================

A frame object represents a single execution context (function call).
Python maintains a stack of frames during program execution.

Frame contains:
- Code object being executed
- Local variables
- Global/Built-in namespaces
- Reference to previous frame
- Instruction pointer
"""

import sys
import inspect
import dis


def demo_frame_basics():
    """Demonstrate basic frame object properties."""
    
    print("=" * 60)
    print("FRAME OBJECT BASICS")
    print("=" * 60)
    
    def inner_function():
        # Get the current frame
        frame = sys._getframe()
        
        print(f"Current frame: {frame}")
        print(f"\nFrame Attributes:")
        print(f"  f_code.co_name  : {frame.f_code.co_name}")  # Function name
        print(f"  f_lineno        : {frame.f_lineno}")  # Current line number
        print(f"  f_locals        : {frame.f_locals}")  # Local variables
        print(f"  f_globals keys  : {list(frame.f_globals.keys())[:5]}...")
        print(f"  f_back          : {frame.f_back.f_code.co_name if frame.f_back else None}")
        
        local_var = 42
        print(f"\nAfter adding local_var:")
        print(f"  f_locals        : {frame.f_locals}")
    
    inner_function()


def demo_frame_stack():
    """Show the call stack of frames."""
    
    print("\n" + "=" * 60)
    print("FRAME STACK (CALL STACK)")
    print("=" * 60)
    
    def level_3():
        print("Call Stack (innermost to outermost):")
        print("-" * 40)
        
        # Walk up the frame stack
        frame = sys._getframe()
        depth = 0
        
        while frame is not None:
            code = frame.f_code
            print(f"  Level {depth}: {code.co_name:20} line {frame.f_lineno}")
            frame = frame.f_back
            depth += 1
    
    def level_2():
        level_3()
    
    def level_1():
        level_2()
    
    level_1()


def demo_frame_structure():
    """Visualize frame structure."""
    
    print("\n" + "=" * 60)
    print("FRAME STRUCTURE VISUALIZATION")
    print("=" * 60)
    
    print("""
┌─────────────────────────────────────────────────────────┐
│                    FRAME OBJECT                          │
├─────────────────────────────────────────────────────────┤
│  f_code        → Code object being executed              │
│  f_locals      → Dict of local variables                 │
│  f_globals     → Dict of global variables                │
│  f_builtins    → Dict of built-in functions              │
│  f_back        → Previous frame (caller's frame)         │
│  f_lasti       → Last instruction index                  │
│  f_lineno      → Current line number                     │
│  f_trace       → Trace function (for debugging)          │
└─────────────────────────────────────────────────────────┘

EXECUTION STACK:
                                    
    ┌──────────────┐               
    │   Frame 3    │ ← Current (top of stack)
    │  inner_func  │               
    ├──────────────┤               
    │   f_back ────┼──┐            
    └──────────────┘  │            
                      ▼            
    ┌──────────────┐               
    │   Frame 2    │               
    │  outer_func  │               
    ├──────────────┤               
    │   f_back ────┼──┐            
    └──────────────┘  │            
                      ▼            
    ┌──────────────┐               
    │   Frame 1    │               
    │   <module>   │               
    ├──────────────┤               
    │   f_back ────┼──→ None       
    └──────────────┘               
""")


def demo_frame_locals_vs_globals():
    """Demonstrate local vs global variable lookup in frames."""
    
    print("\n" + "=" * 60)
    print("LOCALS vs GLOBALS in FRAMES")
    print("=" * 60)
    
    global_var = "I'm global"
    
    def outer():
        enclosing_var = "I'm enclosing"
        
        def inner():
            local_var = "I'm local"
            
            frame = sys._getframe()
            
            print("Variable Lookup Order (LEGB):")
            print(f"  1. Local      : {frame.f_locals.get('local_var')}")
            print(f"  2. Enclosing  : (captured in closure, not in f_locals)")
            print(f"  3. Global     : {frame.f_globals.get('global_var')}")
            print(f"  4. Built-in   : {frame.f_builtins.get('print')}")
            
            # Access enclosing variable
            print(f"\n  Enclosing var accessed: {enclosing_var}")
        
        inner()
    
    outer()


def demo_frame_and_bytecode():
    """Show relationship between frames and bytecode execution."""
    
    print("\n" + "=" * 60)
    print("FRAMES AND BYTECODE EXECUTION")
    print("=" * 60)
    
    def calculate(x, y):
        result = x + y
        return result * 2
    
    print("Function: calculate(x, y) = (x + y) * 2")
    print("\nBytecode:")
    dis.dis(calculate)
    
    print("""
Frame During Execution of calculate(3, 4):
┌─────────────────────────────────────────────┐
│ f_code: <code object calculate>             │
│ f_locals: {'x': 3, 'y': 4, 'result': 7}    │
│ f_lasti: (instruction pointer position)     │
│                                             │
│ VALUE STACK:                                │
│   [3]         after LOAD_FAST x             │
│   [3, 4]      after LOAD_FAST y             │
│   [7]         after BINARY_ADD              │
│   []          after STORE_FAST result       │
│   [7]         after LOAD_FAST result        │
│   [7, 2]      after LOAD_CONST 2            │
│   [14]        after BINARY_MULTIPLY         │
│   → Returns 14                              │
└─────────────────────────────────────────────┘
""")
    
    print(f"Actual result: calculate(3, 4) = {calculate(3, 4)}")


def demo_inspect_module():
    """Using inspect module for frame introspection."""
    
    print("\n" + "=" * 60)
    print("USING INSPECT MODULE")
    print("=" * 60)
    
    def function_a():
        function_b()
    
    def function_b():
        function_c()
    
    def function_c():
        # Get full stack info using inspect
        print("Stack using inspect.stack():")
        print("-" * 40)
        
        for frame_info in inspect.stack():
            print(f"  Function: {frame_info.function:15} "
                  f"Line: {frame_info.lineno:4} "
                  f"File: {frame_info.filename.split('/')[-1]}")
        
        # Current frame info
        print("\nCurrent frame info:")
        current = inspect.currentframe()
        if current:
            info = inspect.getframeinfo(current)
            print(f"  Function: {info.function}")
            print(f"  File: {info.filename}")
            print(f"  Line: {info.lineno}")
    
    function_a()


def demo_recursion_frames():
    """Show how recursion creates multiple frames."""
    
    print("\n" + "=" * 60)
    print("RECURSION AND FRAME STACK")
    print("=" * 60)
    
    def factorial(n, depth=0):
        frame = sys._getframe()
        print(f"{'  ' * depth}Frame {depth}: factorial({n}) at {id(frame)}")
        
        if n <= 1:
            return 1
        return n * factorial(n - 1, depth + 1)
    
    print("Calculating factorial(5):")
    print("-" * 40)
    result = factorial(5)
    print(f"\nResult: {result}")
    
    print(f"\nRecursion limit: {sys.getrecursionlimit()}")
    print("Each recursive call creates a NEW frame object!")


def demo_frame_facts():
    """Key facts about frame objects."""
    
    print("\n" + "=" * 60)
    print("KEY FACTS ABOUT FRAME OBJECTS")
    print("=" * 60)
    
    print("""
📌 FACTS TO REMEMBER:

1. FRAME CREATION
   • A new frame is created for EVERY function call
   • Frames are allocated on the heap (not C stack in modern Python)
   • Frame objects can be accessed via sys._getframe()

2. FRAME CONTENTS
   • f_code: The code object being executed
   • f_locals: Dictionary of local variables
   • f_globals: Dictionary of global variables
   • f_back: Link to the calling frame (previous in stack)
   • f_lineno: Current line number being executed

3. FRAME LIFECYCLE
   • Created when function is called
   • Active while function executes
   • Destroyed when function returns (unless referenced)

4. PERFORMANCE NOTES
   • sys._getframe() is slow - avoid in hot paths
   • Frame objects keep variables alive (memory consideration)
   • Python 3.11+ has faster frame creation

5. DEBUGGING USE
   • Debuggers use frames to inspect state
   • f_trace allows setting trace functions
   • inspect.stack() provides formatted frame info

6. RECURSION
   • Each recursive call = new frame
   • Deep recursion = many frames = stack overflow risk
   • Default recursion limit: ~1000 (sys.getrecursionlimit())
""")


if __name__ == "__main__":
    demo_frame_basics()
    demo_frame_stack()
    demo_frame_structure()
    demo_frame_locals_vs_globals()
    demo_frame_and_bytecode()
    demo_inspect_module()
    demo_recursion_frames()
    demo_frame_facts()
