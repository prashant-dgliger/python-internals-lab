"""
Closures in Python
==================

A closure is a function that remembers values from its enclosing scope
even when the scope is no longer active.

Closures are created when:
1. There's a nested function
2. The nested function references variables from the outer function
3. The outer function returns the nested function
"""

import dis


def demo_closure_basics():
    """Demonstrate basic closure behavior."""
    
    print("=" * 60)
    print("CLOSURE BASICS")
    print("=" * 60)
    
    def outer(x):
        # x is a "free variable" for inner()
        def inner(y):
            return x + y  # inner "closes over" x
        return inner
    
    # Create closures with different captured values
    add_5 = outer(5)
    add_10 = outer(10)
    
    print(f"add_5(3) = {add_5(3)}")   # 5 + 3 = 8
    print(f"add_10(3) = {add_10(3)}") # 10 + 3 = 13
    
    # Examine the closure
    print(f"\nadd_5 function: {add_5}")
    print(f"add_5.__closure__: {add_5.__closure__}")
    print(f"Captured value: {add_5.__closure__[0].cell_contents}")


def demo_closure_vs_regular():
    """Compare closures with regular functions."""
    
    print("\n" + "=" * 60)
    print("CLOSURE VS REGULAR FUNCTION")
    print("=" * 60)
    
    # Regular function - no closure
    def regular_function(x):
        return x * 2
    
    # Closure - captures outer variable
    def make_multiplier(factor):
        def multiply(x):
            return x * factor
        return multiply
    
    times_3 = make_multiplier(3)
    
    print(f"regular_function.__closure__: {regular_function.__closure__}")
    print(f"times_3.__closure__: {times_3.__closure__}")
    
    print(f"\nClosure captures: {times_3.__closure__[0].cell_contents}")
    print(f"times_3(5) = {times_3(5)}")


def demo_closure_internals():
    """Show how closures work internally."""
    
    print("\n" + "=" * 60)
    print("CLOSURE INTERNALS (BYTECODE)")
    print("=" * 60)
    
    def outer(x):
        def inner():
            return x
        return inner
    
    print("Outer function bytecode:")
    print("-" * 40)
    dis.dis(outer)
    
    print("\nInner function bytecode (after creation):")
    print("-" * 40)
    closure = outer(42)
    dis.dis(closure)
    
    print("""
KEY BYTECODE INSTRUCTIONS:
• MAKE_FUNCTION: Creates function with closure
• LOAD_DEREF: Load from cell (closure variable)
• STORE_DEREF: Store to cell (closure variable)
• LOAD_CLOSURE: Load cell for creating closure
""")


def demo_closure_cell_objects():
    """Explain cell objects that hold closure variables."""
    
    print("\n" + "=" * 60)
    print("CELL OBJECTS")
    print("=" * 60)
    
    def outer():
        x = 10
        
        def inner():
            return x
        
        # x is now in a cell object
        return inner, x
    
    inner_func, x_value = outer()
    
    print(f"Cell object: {inner_func.__closure__[0]}")
    print(f"Cell type: {type(inner_func.__closure__[0])}")
    print(f"Cell contents: {inner_func.__closure__[0].cell_contents}")
    
    print("""
CELL OBJECTS:
────────────
• Created for variables used in nested functions
• Allow sharing between outer and inner functions
• Stored in __closure__ tuple on function objects
• Accessed via LOAD_DEREF/STORE_DEREF bytecode
""")


def demo_closure_mutation():
    """Show how closures can mutate captured variables."""
    
    print("\n" + "=" * 60)
    print("MUTATING CLOSURE VARIABLES")
    print("=" * 60)
    
    def counter():
        count = 0
        
        def increment():
            nonlocal count  # Required to modify closure variable
            count += 1
            return count
        
        def get_count():
            return count
        
        return increment, get_count
    
    inc, get = counter()
    
    print(f"Initial: {get()}")
    print(f"After inc(): {inc()}")
    print(f"After inc(): {inc()}")
    print(f"After inc(): {inc()}")
    
    print("""
NONLOCAL KEYWORD:
────────────────
• Required to MODIFY variables from enclosing scope
• Without nonlocal, assignment creates new local variable
• Only works for enclosing function scope (not global)
""")


def demo_closure_common_pitfall():
    """Demonstrate the famous closure loop pitfall."""
    
    print("\n" + "=" * 60)
    print("COMMON CLOSURE PITFALL: LOOP VARIABLE CAPTURE")
    print("=" * 60)
    
    # WRONG: All closures share the same variable
    functions_wrong = []
    for i in range(3):
        functions_wrong.append(lambda: i)
    
    print("Wrong way (late binding):")
    for f in functions_wrong:
        print(f"  f() = {f()}")  # All return 2!
    
    # CORRECT: Capture current value with default argument
    functions_right = []
    for i in range(3):
        functions_right.append(lambda x=i: x)
    
    print("\nCorrect way (default argument):")
    for f in functions_right:
        print(f"  f() = {f()}")  # Returns 0, 1, 2
    
    print("""
EXPLANATION:
───────────
• Lambda captures REFERENCE to variable, not VALUE
• Loop variable i changes; all lambdas see final value
• Default argument evaluated at definition time
• Alternative: Use functools.partial or nested function
""")


def demo_closure_use_cases():
    """Show practical use cases for closures."""
    
    print("\n" + "=" * 60)
    print("PRACTICAL CLOSURE USE CASES")
    print("=" * 60)
    
    # 1. Data encapsulation (poor man's private variable)
    def make_account(initial_balance):
        balance = initial_balance
        
        def deposit(amount):
            nonlocal balance
            balance += amount
            return balance
        
        def withdraw(amount):
            nonlocal balance
            if amount <= balance:
                balance -= amount
                return balance
            return "Insufficient funds"
        
        def get_balance():
            return balance
        
        return deposit, withdraw, get_balance
    
    deposit, withdraw, balance = make_account(100)
    print("1. Data Encapsulation (Bank Account):")
    print(f"   Initial: ${balance()}")
    print(f"   Deposit $50: ${deposit(50)}")
    print(f"   Withdraw $30: ${withdraw(30)}")
    
    # 2. Factory functions
    def make_power_func(exponent):
        def power(base):
            return base ** exponent
        return power
    
    square = make_power_func(2)
    cube = make_power_func(3)
    
    print("\n2. Factory Functions:")
    print(f"   square(5) = {square(5)}")
    print(f"   cube(5) = {cube(5)}")
    
    # 3. Callback with state
    def make_callback(prefix):
        count = 0
        def callback(message):
            nonlocal count
            count += 1
            print(f"   {prefix}[{count}]: {message}")
        return callback
    
    logger = make_callback("LOG")
    print("\n3. Callback with State:")
    logger("First message")
    logger("Second message")


def demo_closure_facts():
    """Key facts about closures."""
    
    print("\n" + "=" * 60)
    print("KEY FACTS ABOUT CLOSURES")
    print("=" * 60)
    
    print("""
📌 CLOSURE FACTS TO REMEMBER:

1. DEFINITION
   • Function + captured environment
   • Remembers enclosing scope variables
   • Created when nested function references outer variables

2. DETECTION
   • func.__closure__ is not None → closure
   • func.__code__.co_freevars → names of captured variables
   • func.__closure__[i].cell_contents → actual values

3. MECHANISM
   • Uses "cell" objects to share variables
   • LOAD_DEREF / STORE_DEREF bytecode operations
   • Variables live in cells, not regular locals

4. NONLOCAL
   • Required to MODIFY captured variables
   • Without it, assignment creates local variable
   • Different from global (which uses global scope)

5. LATE BINDING
   • Closures capture REFERENCES, not VALUES
   • Loop variable pitfall: all closures share same var
   • Fix: use default argument or functools.partial

6. USE CASES
   • Factory functions
   • Decorators
   • Callbacks with state
   • Data encapsulation
   • Partial application
""")


if __name__ == "__main__":
    demo_closure_basics()
    demo_closure_vs_regular()
    demo_closure_internals()
    demo_closure_cell_objects()
    demo_closure_mutation()
    demo_closure_common_pitfall()
    demo_closure_use_cases()
    demo_closure_facts()
