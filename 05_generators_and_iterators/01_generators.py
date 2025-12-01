"""
Generators and Iterators
========================

Generators are a powerful way to create iterators lazily.
They use yield to produce values one at a time.

Key concepts:
- Iterator protocol: __iter__() and __next__()
- Generator functions: use yield
- Generator expressions: (x for x in iterable)
- Generator states and send()
"""


def demo_iterator_protocol():
    """Understand the iterator protocol."""
    
    print("Iterator Protocol:")
    print("=" * 40)
    
    # Every iterator must implement:
    # - __iter__(): return the iterator object
    # - __next__(): return the next value or raise StopIteration
    
    class CountDown:
        def __init__(self, start):
            self.start = start
        
        def __iter__(self):
            return self
        
        def __next__(self):
            if self.start <= 0:
                raise StopIteration
            self.start -= 1
            return self.start + 1
    
    print("Custom iterator countdown:")
    for num in CountDown(5):
        print(f"  {num}")
    
    # Behind the scenes of a for loop
    print("\nManual iteration:")
    countdown = CountDown(3)
    iterator = iter(countdown)  # Calls __iter__()
    print(f"  {next(iterator)}")  # Calls __next__()
    print(f"  {next(iterator)}")
    print(f"  {next(iterator)}")


def demo_generator_basics():
    """Introduction to generator functions."""
    
    print("\n\nGenerator Functions:")
    print("=" * 40)
    
    def count_up_to(n):
        """A simple generator function."""
        count = 1
        while count <= n:
            yield count
            count += 1
    
    # Calling a generator function returns a generator object
    gen = count_up_to(5)
    print(f"Generator object: {gen}")
    print(f"Type: {type(gen)}")
    
    # Iterate through the generator
    print("\nValues from generator:")
    for num in gen:
        print(f"  {num}")
    
    # Generator is exhausted after one pass
    print(f"\nGenerator exhausted: {list(gen)}")


def demo_generator_states():
    """Explore generator internal states."""
    
    print("\n\nGenerator States:")
    print("=" * 40)
    
    import inspect
    
    def my_generator():
        yield 1
        yield 2
        yield 3
    
    gen = my_generator()
    
    print(f"Initial state: {inspect.getgeneratorstate(gen)}")
    
    next(gen)
    print(f"After first next(): {inspect.getgeneratorstate(gen)}")
    
    next(gen)
    next(gen)
    
    try:
        next(gen)
    except StopIteration:
        print(f"After exhaustion: {inspect.getgeneratorstate(gen)}")


def demo_generator_expressions():
    """Generator expressions vs list comprehensions."""
    
    print("\n\nGenerator Expressions:")
    print("=" * 40)
    
    import sys
    
    # List comprehension - creates entire list in memory
    list_comp = [x * x for x in range(1000)]
    
    # Generator expression - creates values lazily
    gen_exp = (x * x for x in range(1000))
    
    print(f"List comprehension size: {sys.getsizeof(list_comp)} bytes")
    print(f"Generator expression size: {sys.getsizeof(gen_exp)} bytes")
    
    # Generator expressions are memory efficient for large data
    print(f"\nSum with generator: {sum(x * x for x in range(1000000))}")


def demo_send_and_throw():
    """Send values into generators and handle exceptions."""
    
    print("\n\nSend and Throw:")
    print("=" * 40)
    
    def accumulator():
        """Generator that accumulates sent values."""
        total = 0
        while True:
            value = yield total
            if value is not None:
                total += value
    
    acc = accumulator()
    print(f"Initial: {next(acc)}")  # Prime the generator
    print(f"Send 10: {acc.send(10)}")
    print(f"Send 20: {acc.send(20)}")
    print(f"Send 5: {acc.send(5)}")
    
    # close() terminates the generator
    acc.close()


def demo_yield_from():
    """yield from for delegating to sub-generators."""
    
    print("\n\nyield from (Delegation):")
    print("=" * 40)
    
    def chain(*iterables):
        """Chain multiple iterables together."""
        for iterable in iterables:
            yield from iterable
    
    result = list(chain([1, 2], [3, 4], [5, 6]))
    print(f"Chained result: {result}")
    
    # Nested generator delegation
    def flatten(nested):
        """Flatten nested lists."""
        for item in nested:
            if isinstance(item, list):
                yield from flatten(item)
            else:
                yield item
    
    nested = [1, [2, 3, [4, 5]], 6, [7, 8]]
    print(f"Flattened: {list(flatten(nested))}")


def demo_generator_based_coroutine():
    """Generators as simple coroutines (pre-async/await)."""
    
    print("\n\nGenerator-based Coroutines:")
    print("=" * 40)
    
    def grep(pattern):
        """A simple grep-like coroutine."""
        print(f"  Looking for: {pattern}")
        while True:
            line = yield
            if pattern in line:
                print(f"  Found: {line}")
    
    # Create and prime the coroutine
    g = grep("Python")
    next(g)  # Prime it
    
    # Send lines to search
    g.send("Hello World")
    g.send("Python is great")
    g.send("Java is also popular")
    g.send("I love Python programming")
    
    g.close()


def demo_infinite_generators():
    """Generators can represent infinite sequences."""
    
    print("\n\nInfinite Generators:")
    print("=" * 40)
    
    def fibonacci():
        """Infinite Fibonacci sequence."""
        a, b = 0, 1
        while True:
            yield a
            a, b = b, a + b
    
    def take(n, iterable):
        """Take first n items from an iterable."""
        for i, item in enumerate(iterable):
            if i >= n:
                break
            yield item
    
    print("First 10 Fibonacci numbers:")
    fib = fibonacci()
    print(f"  {list(take(10, fib))}")
    
    # itertools has many useful infinite iterators
    from itertools import count, cycle, islice
    
    print("\nUsing itertools:")
    print(f"  count(10): {list(islice(count(10), 5))}")
    print(f"  cycle('AB'): {list(islice(cycle('AB'), 6))}")


if __name__ == "__main__":
    demo_iterator_protocol()
    demo_generator_basics()
    demo_generator_states()
    demo_generator_expressions()
    demo_send_and_throw()
    demo_yield_from()
    demo_generator_based_coroutine()
    demo_infinite_generators()
