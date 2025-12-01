"""
Decorators Deep Dive
====================

Decorators are functions that modify other functions or classes.
Understanding how they work reveals Python's first-class function nature.

Key concepts:
- Functions are objects
- Closures capture variables
- @decorator is syntactic sugar for func = decorator(func)
"""

import functools
import time


def demo_function_as_object():
    """Functions are first-class objects in Python."""
    
    print("Functions as Objects:")
    print("=" * 40)
    
    def greet(name):
        """Say hello to someone."""
        return f"Hello, {name}!"
    
    # Functions have attributes
    print(f"Function name: {greet.__name__}")
    print(f"Docstring: {greet.__doc__}")
    print(f"Module: {greet.__module__}")
    
    # Functions can be assigned to variables
    say_hi = greet
    print(f"Assigned to variable: {say_hi('Alice')}")
    
    # Functions can be passed as arguments
    def apply_function(func, arg):
        return func(arg)
    
    result = apply_function(greet, "Bob")
    print(f"Passed as argument: {result}")
    
    # Functions can be returned from functions
    def create_greeter(greeting):
        def greeter(name):
            return f"{greeting}, {name}!"
        return greeter
    
    spanish_greet = create_greeter("Hola")
    print(f"Returned from function: {spanish_greet('Carlos')}")


def demo_simple_decorator():
    """Demonstrate a simple decorator."""
    
    print("\n\nSimple Decorator:")
    print("=" * 40)
    
    def uppercase_decorator(func):
        def wrapper(*args, **kwargs):
            result = func(*args, **kwargs)
            return result.upper()
        return wrapper
    
    @uppercase_decorator
    def greet(name):
        return f"Hello, {name}"
    
    # Equivalent to: greet = uppercase_decorator(greet)
    print(f"Decorated result: {greet('Alice')}")
    
    # Note: function metadata is lost
    print(f"Function name: {greet.__name__}")  # 'wrapper', not 'greet'


def demo_functools_wraps():
    """Use functools.wraps to preserve function metadata."""
    
    print("\n\nPreserving Metadata with @wraps:")
    print("=" * 40)
    
    def my_decorator(func):
        @functools.wraps(func)  # Preserves metadata
        def wrapper(*args, **kwargs):
            """Wrapper docstring."""
            return func(*args, **kwargs)
        return wrapper
    
    @my_decorator
    def example_function():
        """Original docstring."""
        pass
    
    print(f"Function name: {example_function.__name__}")
    print(f"Docstring: {example_function.__doc__}")
    print(f"Wrapped function: {example_function.__wrapped__}")


def demo_decorator_with_arguments():
    """Decorators that take arguments."""
    
    print("\n\nDecorator with Arguments:")
    print("=" * 40)
    
    def repeat(times):
        def decorator(func):
            @functools.wraps(func)
            def wrapper(*args, **kwargs):
                results = []
                for _ in range(times):
                    results.append(func(*args, **kwargs))
                return results
            return wrapper
        return decorator
    
    @repeat(times=3)
    def say_hello():
        return "Hello!"
    
    # Equivalent to: say_hello = repeat(times=3)(say_hello)
    print(f"Repeated 3 times: {say_hello()}")


def demo_class_decorator():
    """Decorators can also be classes."""
    
    print("\n\nClass as Decorator:")
    print("=" * 40)
    
    class CountCalls:
        def __init__(self, func):
            functools.update_wrapper(self, func)
            self.func = func
            self.count = 0
        
        def __call__(self, *args, **kwargs):
            self.count += 1
            print(f"  Call #{self.count}")
            return self.func(*args, **kwargs)
    
    @CountCalls
    def say_hello(name):
        return f"Hello, {name}!"
    
    say_hello("Alice")
    say_hello("Bob")
    say_hello("Charlie")
    print(f"Total calls: {say_hello.count}")


def demo_practical_decorators():
    """Practical decorator examples."""
    
    print("\n\nPractical Decorators:")
    print("=" * 40)
    
    # Timing decorator
    def timer(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            start = time.perf_counter()
            result = func(*args, **kwargs)
            end = time.perf_counter()
            print(f"  {func.__name__} took {end - start:.6f} seconds")
            return result
        return wrapper
    
    # Memoization decorator
    def memoize(func):
        cache = {}
        @functools.wraps(func)
        def wrapper(*args):
            if args not in cache:
                cache[args] = func(*args)
            return cache[args]
        wrapper.cache = cache
        return wrapper
    
    @timer
    def slow_function():
        time.sleep(0.1)
        return "Done"
    
    @memoize
    def fibonacci(n):
        if n < 2:
            return n
        return fibonacci(n - 1) + fibonacci(n - 2)
    
    print("Timer decorator:")
    slow_function()
    
    print("\nMemoization decorator:")
    print(f"fibonacci(30) = {fibonacci(30)}")
    print(f"Cache size: {len(fibonacci.cache)}")


def demo_decorator_stacking():
    """Multiple decorators can be stacked."""
    
    print("\n\nStacking Decorators:")
    print("=" * 40)
    
    def bold(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            return f"<b>{func(*args, **kwargs)}</b>"
        return wrapper
    
    def italic(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            return f"<i>{func(*args, **kwargs)}</i>"
        return wrapper
    
    @bold
    @italic
    def greet(name):
        return f"Hello, {name}"
    
    # Equivalent to: greet = bold(italic(greet))
    # Applied bottom-up, executed top-down
    print(f"Stacked result: {greet('Alice')}")


if __name__ == "__main__":
    demo_function_as_object()
    demo_simple_decorator()
    demo_functools_wraps()
    demo_decorator_with_arguments()
    demo_class_decorator()
    demo_practical_decorators()
    demo_decorator_stacking()
