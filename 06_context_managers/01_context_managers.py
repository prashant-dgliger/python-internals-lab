"""
Context Managers
================

Context managers handle setup and teardown automatically.
They implement the context manager protocol: __enter__ and __exit__.

Common uses:
- File handling
- Database connections
- Locks and synchronization
- Temporary changes to state
"""

import contextlib
import time


def demo_context_manager_protocol():
    """Understand the context manager protocol."""
    
    print("Context Manager Protocol:")
    print("=" * 40)
    
    class ManagedResource:
        def __init__(self, name):
            self.name = name
            print(f"  Creating resource: {name}")
        
        def __enter__(self):
            print(f"  Entering context: {self.name}")
            return self  # This is what 'as' binds to
        
        def __exit__(self, exc_type, exc_val, exc_tb):
            print(f"  Exiting context: {self.name}")
            if exc_type:
                print(f"  Exception occurred: {exc_type.__name__}: {exc_val}")
            return False  # Don't suppress exceptions
    
    print("Using with statement:")
    with ManagedResource("test") as resource:
        print(f"  Inside context: {resource.name}")
    
    print("\nWith exception:")
    try:
        with ManagedResource("error-test"):
            raise ValueError("Something went wrong")
    except ValueError:
        print("  Exception was propagated")


def demo_exception_handling():
    """Context managers can suppress exceptions."""
    
    print("\n\nException Handling:")
    print("=" * 40)
    
    class SuppressErrors:
        def __init__(self, *exception_types):
            self.exception_types = exception_types
        
        def __enter__(self):
            return self
        
        def __exit__(self, exc_type, exc_val, exc_tb):
            if exc_type and issubclass(exc_type, self.exception_types):
                print(f"  Suppressed: {exc_type.__name__}: {exc_val}")
                return True  # Suppress the exception
            return False
    
    print("Suppressing ValueError:")
    with SuppressErrors(ValueError, TypeError):
        raise ValueError("This will be suppressed")
    
    print("After suppressed exception - code continues!")
    
    # contextlib.suppress does the same thing
    print("\nUsing contextlib.suppress:")
    with contextlib.suppress(ZeroDivisionError):
        result = 1 / 0
    print("Continued after division by zero!")


def demo_contextmanager_decorator():
    """Use @contextmanager to create context managers with generators."""
    
    print("\n\n@contextmanager Decorator:")
    print("=" * 40)
    
    @contextlib.contextmanager
    def timer(name):
        """Time a block of code."""
        start = time.perf_counter()
        print(f"  Starting: {name}")
        try:
            yield  # Control goes to the with block
        finally:
            elapsed = time.perf_counter() - start
            print(f"  {name} took {elapsed:.4f} seconds")
    
    with timer("sleep operation"):
        time.sleep(0.1)
    
    @contextlib.contextmanager
    def temporary_value(obj, attr, value):
        """Temporarily change an attribute."""
        original = getattr(obj, attr)
        setattr(obj, attr, value)
        try:
            yield
        finally:
            setattr(obj, attr, original)
    
    class Config:
        debug = False
    
    print(f"\nOriginal debug: {Config.debug}")
    with temporary_value(Config, 'debug', True):
        print(f"Inside context debug: {Config.debug}")
    print(f"After context debug: {Config.debug}")


def demo_nested_contexts():
    """Multiple context managers can be nested."""
    
    print("\n\nNested Context Managers:")
    print("=" * 40)
    
    @contextlib.contextmanager
    def context(name):
        print(f"  Entering {name}")
        try:
            yield name
        finally:
            print(f"  Exiting {name}")
    
    # Nested with statements
    print("Nested syntax:")
    with context("A"):
        with context("B"):
            print("  Inside both")
    
    # Multiple contexts in one with (Python 3.1+)
    print("\nMultiple in one with:")
    with context("X"), context("Y"):
        print("  Inside both")
    
    # Using ExitStack for dynamic number of contexts
    print("\nUsing ExitStack:")
    with contextlib.ExitStack() as stack:
        contexts = [stack.enter_context(context(name)) for name in ["P", "Q", "R"]]
        print(f"  Entered: {contexts}")


def demo_contextlib_utilities():
    """Explore other contextlib utilities."""
    
    print("\n\nContextlib Utilities:")
    print("=" * 40)
    
    # closing - add close() method support
    class Connection:
        def close(self):
            print("  Connection closed")
    
    print("contextlib.closing:")
    with contextlib.closing(Connection()) as conn:
        print("  Using connection")
    
    # redirect_stdout
    import io
    
    print("\ncontextlib.redirect_stdout:")
    f = io.StringIO()
    with contextlib.redirect_stdout(f):
        print("This goes to StringIO")
    print(f"  Captured: {f.getvalue()!r}")
    
    # nullcontext - a no-op context manager
    print("\ncontextlib.nullcontext:")
    use_context = False
    cm = context("real") if use_context else contextlib.nullcontext("null")
    with cm as value:
        print(f"  Value: {value}")


def demo_async_context_manager():
    """Async context managers for asyncio."""
    
    print("\n\nAsync Context Manager:")
    print("=" * 40)
    
    import asyncio
    
    class AsyncResource:
        async def __aenter__(self):
            print("  Async entering...")
            await asyncio.sleep(0.01)
            return self
        
        async def __aexit__(self, exc_type, exc_val, exc_tb):
            print("  Async exiting...")
            await asyncio.sleep(0.01)
            return False
    
    async def main():
        async with AsyncResource() as resource:
            print("  Inside async context")
    
    asyncio.run(main())
    
    # Using @asynccontextmanager
    @contextlib.asynccontextmanager
    async def async_timer(name):
        start = time.perf_counter()
        try:
            yield
        finally:
            print(f"  {name} took {time.perf_counter() - start:.4f}s")
    
    async def main2():
        async with async_timer("async operation"):
            await asyncio.sleep(0.05)
    
    print("\nAsync timer:")
    asyncio.run(main2())


def demo_practical_patterns():
    """Practical context manager patterns."""
    
    print("\n\nPractical Patterns:")
    print("=" * 40)
    
    # Transaction-like pattern
    @contextlib.contextmanager
    def transaction(data):
        """Rollback on failure."""
        backup = data.copy()
        try:
            yield data
        except Exception:
            data.clear()
            data.update(backup)
            raise
    
    data = {"key": "original"}
    print(f"Before: {data}")
    
    try:
        with transaction(data):
            data["key"] = "modified"
            data["new"] = "value"
            raise ValueError("Simulated error")
    except ValueError:
        pass
    
    print(f"After failed transaction: {data}")
    
    # Change directory pattern
    import os
    
    @contextlib.contextmanager
    def cd(path):
        """Temporarily change directory."""
        old_path = os.getcwd()
        os.chdir(path)
        try:
            yield
        finally:
            os.chdir(old_path)
    
    print(f"\nCurrent dir: {os.path.basename(os.getcwd())}")
    with cd("/tmp"):
        print(f"Inside context: {os.path.basename(os.getcwd())}")
    print(f"After context: {os.path.basename(os.getcwd())}")


if __name__ == "__main__":
    demo_context_manager_protocol()
    demo_exception_handling()
    demo_contextmanager_decorator()
    demo_nested_contexts()
    demo_contextlib_utilities()
    demo_async_context_manager()
    demo_practical_patterns()


# Helper for nested contexts demo
@contextlib.contextmanager
def context(name):
    print(f"  Entering {name}")
    try:
        yield name
    finally:
        print(f"  Exiting {name}")
