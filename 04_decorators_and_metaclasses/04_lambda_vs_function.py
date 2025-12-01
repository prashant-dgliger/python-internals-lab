"""
Lambda vs Normal Functions
==========================

Lambda functions are anonymous, single-expression functions.
Understanding the differences helps choose the right approach.
"""

import dis
import sys


def demo_basic_comparison():
    """Compare lambda and regular function syntax."""
    
    print("=" * 60)
    print("LAMBDA VS NORMAL FUNCTION: BASICS")
    print("=" * 60)
    
    # Normal function
    def add_normal(a, b):
        """Add two numbers."""
        return a + b
    
    # Lambda function
    add_lambda = lambda a, b: a + b
    
    print("Normal function:")
    print(f"  def add_normal(a, b): return a + b")
    print(f"  add_normal(3, 4) = {add_normal(3, 4)}")
    
    print("\nLambda function:")
    print(f"  add_lambda = lambda a, b: a + b")
    print(f"  add_lambda(3, 4) = {add_lambda(3, 4)}")
    
    print("\nBoth produce the same result!")


def demo_key_differences():
    """Show key differences between lambda and normal functions."""
    
    print("\n" + "=" * 60)
    print("KEY DIFFERENCES")
    print("=" * 60)
    
    def normal_func(x):
        """This is a docstring."""
        y = x * 2
        return y + 1
    
    lambda_func = lambda x: x * 2 + 1
    
    print("ATTRIBUTE COMPARISON:")
    print("-" * 40)
    print(f"{'Attribute':<20} {'Normal':<20} {'Lambda':<20}")
    print("-" * 60)
    
    print(f"{'__name__':<20} {normal_func.__name__:<20} {lambda_func.__name__:<20}")
    print(f"{'__doc__':<20} {str(normal_func.__doc__)[:17]:<20} {str(lambda_func.__doc__):<20}")
    print(f"{'type()':<20} {type(normal_func).__name__:<20} {type(lambda_func).__name__:<20}")
    
    print("""
SYNTACTIC DIFFERENCES:
────────────────────────
Normal Function:
• Has a name
• Can have docstring
• Can have multiple statements
• Can have multiple return points
• Uses 'def' keyword

Lambda Function:
• Anonymous (name is '<lambda>')
• No docstring support
• Single expression only
• Implicit return
• Uses 'lambda' keyword
""")


def demo_bytecode_comparison():
    """Compare bytecode of lambda vs normal function."""
    
    print("\n" + "=" * 60)
    print("BYTECODE COMPARISON")
    print("=" * 60)
    
    def square_normal(x):
        return x * x
    
    square_lambda = lambda x: x * x
    
    print("Normal function bytecode:")
    dis.dis(square_normal)
    
    print("\nLambda function bytecode:")
    dis.dis(square_lambda)
    
    print("\n→ The bytecode is IDENTICAL!")
    print("→ No performance difference in the function body!")


def demo_when_to_use_lambda():
    """Show appropriate use cases for lambda."""
    
    print("\n" + "=" * 60)
    print("WHEN TO USE LAMBDA")
    print("=" * 60)
    
    print("✓ GOOD USE CASES:")
    print("-" * 40)
    
    # 1. With higher-order functions
    numbers = [1, 2, 3, 4, 5]
    
    squared = list(map(lambda x: x**2, numbers))
    print(f"1. map(): {squared}")
    
    evens = list(filter(lambda x: x % 2 == 0, numbers))
    print(f"2. filter(): {evens}")
    
    data = [(1, 'z'), (2, 'a'), (3, 'm')]
    sorted_data = sorted(data, key=lambda x: x[1])
    print(f"3. sorted(): {sorted_data}")
    
    # 2. Short callbacks
    print(f"4. Callbacks: button.on_click(lambda e: print('Clicked!'))")
    
    # 3. Dictionary of functions
    operations = {
        'add': lambda a, b: a + b,
        'sub': lambda a, b: a - b,
        'mul': lambda a, b: a * b,
    }
    print(f"5. Function dict: operations['add'](5, 3) = {operations['add'](5, 3)}")


def demo_when_not_to_use_lambda():
    """Show when NOT to use lambda."""
    
    print("\n" + "=" * 60)
    print("WHEN NOT TO USE LAMBDA")
    print("=" * 60)
    
    print("✗ BAD USE CASES:")
    print("-" * 40)
    
    print("""
1. ASSIGNING TO VARIABLE (defeats the purpose):
   ✗ Bad:  multiply = lambda x, y: x * y
   ✓ Good: def multiply(x, y): return x * y

2. COMPLEX LOGIC:
   ✗ Bad:  lambda x: x if x > 0 else (-x if x < 0 else 0)
   ✓ Good: def absolute(x):
               if x > 0:
                   return x
               elif x < 0:
                   return -x
               return 0

3. NEEDS DOCUMENTATION:
   ✗ Lambda can't have docstrings
   ✓ Normal function can document behavior

4. NEEDS MULTIPLE STATEMENTS:
   ✗ Lambda can't have statements
   ✓ Normal function can have any logic

5. DEBUGGING:
   ✗ Lambda shows as '<lambda>' in tracebacks
   ✓ Normal function shows actual name
""")


def demo_lambda_in_closures():
    """Show lambda behavior in closures."""
    
    print("\n" + "=" * 60)
    print("LAMBDA IN CLOSURES")
    print("=" * 60)
    
    # Classic pitfall
    print("Classic Loop Pitfall:")
    funcs = [lambda: i for i in range(3)]
    print(f"  [f() for f in funcs] = {[f() for f in funcs]}")  # All 2!
    
    # Fix with default argument
    print("\nFix with default argument:")
    funcs = [lambda i=i: i for i in range(3)]
    print(f"  [f() for f in funcs] = {[f() for f in funcs]}")  # 0, 1, 2
    
    print("""
EXPLANATION:
• Lambda captures variable REFERENCE, not VALUE
• In loop, all lambdas share same 'i' variable
• Default argument evaluated at definition time
""")


def demo_lambda_limitations():
    """Demonstrate lambda limitations."""
    
    print("\n" + "=" * 60)
    print("LAMBDA LIMITATIONS")
    print("=" * 60)
    
    print("""
WHAT LAMBDA CAN'T DO:
─────────────────────

1. NO STATEMENTS (only expressions)
   ✗ lambda x: y = x + 1; return y
   ✗ lambda x: print(x)  # Actually OK, print() returns None
   ✗ lambda x: for i in x: print(i)  # Syntax error

2. NO ANNOTATIONS
   ✗ lambda x: int -> x * 2
   ✓ def func(x: int) -> int: return x * 2

3. NO DOCSTRINGS
   ✗ lambda has no place for documentation
   ✓ def func(): '''docstring'''; return x

4. NO DECORATORS (directly)
   ✗ @decorator
     lambda x: x  # Syntax error
   ✓ f = decorator(lambda x: x)  # Workaround

5. NO WALRUS OPERATOR IN SOME CONTEXTS
   ✗ lambda x: (y := x + 1)  # Works in 3.8+
   ✓ But complex assignments not allowed
""")


def demo_lambda_tricks():
    """Show some lambda tricks and patterns."""
    
    print("\n" + "=" * 60)
    print("LAMBDA TRICKS AND PATTERNS")
    print("=" * 60)
    
    # 1. Immediately invoked
    result = (lambda x, y: x + y)(5, 3)
    print(f"1. IIFE: (lambda x, y: x + y)(5, 3) = {result}")
    
    # 2. Conditional expression
    absolute = lambda x: x if x >= 0 else -x
    print(f"2. Conditional: absolute(-5) = {absolute(-5)}")
    
    # 3. Recursive lambda (with Y combinator concept)
    # Not recommended, but possible
    factorial = (lambda f: lambda n: 1 if n <= 1 else n * f(f)(n-1))(
        lambda f: lambda n: 1 if n <= 1 else n * f(f)(n-1)
    )
    print(f"3. Recursive (tricky): factorial(5) = {factorial(5)}")
    
    # 4. Method chaining support
    data = [1, 2, 3, 4, 5]
    result = list(filter(lambda x: x > 2, map(lambda x: x * 2, data)))
    print(f"4. Chaining: filter+map = {result}")
    
    # 5. Default argument factory
    make_func = lambda default: lambda x=default: x * 2
    double_10 = make_func(10)
    print(f"5. Factory: double_10() = {double_10()}")


def demo_lambda_facts():
    """Key facts about lambda."""
    
    print("\n" + "=" * 60)
    print("KEY FACTS: LAMBDA VS NORMAL FUNCTIONS")
    print("=" * 60)
    
    print("""
📌 FACTS TO REMEMBER:

1. THEY'RE THE SAME THING INTERNALLY
   • Same type: <class 'function'>
   • Same bytecode for same logic
   • Same performance

2. SYNTACTIC DIFFERENCES
   • Lambda: single expression, implicit return
   • Normal: statements, explicit return
   • Lambda: anonymous (__name__ = '<lambda>')
   • Normal: named function

3. WHEN TO USE LAMBDA
   ✓ Short, simple operations
   ✓ Inline with map/filter/sorted
   ✓ Quick callbacks
   ✗ Complex logic
   ✗ Needs documentation
   ✗ Will be reused

4. COMMON GOTCHAS
   • Loop variable capture (late binding)
   • Can't have statements
   • Poor debugging (no name)
   • PEP 8: Don't assign lambda to variable

5. ALTERNATIVES
   • operator module: operator.add, operator.mul
   • functools.partial: for partial application
   • List comprehension: instead of map/filter
   • Named function: for complex logic
""")


if __name__ == "__main__":
    demo_basic_comparison()
    demo_key_differences()
    demo_bytecode_comparison()
    demo_when_to_use_lambda()
    demo_when_not_to_use_lambda()
    demo_lambda_in_closures()
    demo_lambda_limitations()
    demo_lambda_tricks()
    demo_lambda_facts()
