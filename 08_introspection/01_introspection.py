"""
Introspection Tools
===================

Python has powerful introspection capabilities.
You can examine almost any aspect of objects at runtime.

Key modules:
- inspect: Detailed object inspection
- dis: Bytecode disassembly
- sys: System-specific parameters
- types: Dynamic type creation
"""

import inspect
import sys
import types


def demo_basic_introspection():
    """Basic introspection with built-in functions."""
    
    print("Basic Introspection:")
    print("=" * 40)
    
    class Sample:
        """A sample class for introspection."""
        class_attr = "I'm a class attribute"
        
        def __init__(self, value):
            self.value = value
        
        def method(self):
            """A sample method."""
            pass
        
        @property
        def prop(self):
            return self.value
    
    obj = Sample(42)
    
    # type() - get the type
    print(f"type(obj): {type(obj)}")
    
    # isinstance() and issubclass()
    print(f"isinstance(obj, Sample): {isinstance(obj, Sample)}")
    print(f"issubclass(Sample, object): {issubclass(Sample, object)}")
    
    # dir() - list attributes
    print(f"\ndir(obj) (filtered): {[a for a in dir(obj) if not a.startswith('_')]}")
    
    # hasattr(), getattr(), setattr()
    print(f"\nhasattr(obj, 'value'): {hasattr(obj, 'value')}")
    print(f"getattr(obj, 'value'): {getattr(obj, 'value')}")
    
    # vars() - object's __dict__
    print(f"vars(obj): {vars(obj)}")


def demo_inspect_module():
    """Using the inspect module for detailed introspection."""
    
    print("\n\nInspect Module:")
    print("=" * 40)
    
    def example_function(a, b, c=10, *args, **kwargs):
        """Example function with various parameters."""
        local_var = a + b
        return local_var + c
    
    class ExampleClass:
        def method(self, x):
            pass
    
    # Function inspection
    print("Function inspection:")
    sig = inspect.signature(example_function)
    print(f"  Signature: {sig}")
    
    for name, param in sig.parameters.items():
        print(f"  - {name}: kind={param.kind.name}, default={param.default}")
    
    # Source code
    print(f"\nSource file: {inspect.getfile(example_function)}")
    
    # Check types
    print(f"\nType checks:")
    print(f"  isfunction: {inspect.isfunction(example_function)}")
    print(f"  ismethod: {inspect.ismethod(example_function)}")
    print(f"  isclass: {inspect.isclass(ExampleClass)}")
    
    # Get members
    print(f"\nClass members (methods only):")
    for name, value in inspect.getmembers(ExampleClass, inspect.isfunction):
        print(f"  - {name}")


def demo_frame_introspection():
    """Inspect the call stack and frames."""
    
    print("\n\nFrame Introspection:")
    print("=" * 40)
    
    def inner_function():
        # Get current frame
        frame = inspect.currentframe()
        print(f"Current function: {frame.f_code.co_name}")
        print(f"Local variables: {frame.f_locals}")
        print(f"Line number: {frame.f_lineno}")
        
        # Get caller's frame
        caller_frame = frame.f_back
        print(f"\nCaller function: {caller_frame.f_code.co_name}")
        print(f"Caller's locals: {list(caller_frame.f_locals.keys())}")
        
        # Full stack
        print("\nCall stack:")
        for frame_info in inspect.stack()[:4]:  # Limit depth
            print(f"  - {frame_info.function} at line {frame_info.lineno}")
    
    def outer_function():
        outer_var = "I'm in outer"
        inner_function()
    
    outer_function()


def demo_object_attributes():
    """Deep dive into object attributes."""
    
    print("\n\nObject Attributes Deep Dive:")
    print("=" * 40)
    
    class MyClass:
        class_attr = "class level"
        
        def __init__(self):
            self.instance_attr = "instance level"
        
        def method(self):
            pass
        
        @classmethod
        def class_method(cls):
            pass
        
        @staticmethod
        def static_method():
            pass
        
        @property
        def my_property(self):
            return "property value"
    
    obj = MyClass()
    
    # __dict__ vs dir()
    print(f"obj.__dict__: {obj.__dict__}")
    print(f"MyClass.__dict__ keys: {list(MyClass.__dict__.keys())}")
    
    # Attribute lookup chain
    print(f"\nAttribute lookup (MRO): {[c.__name__ for c in MyClass.__mro__]}")
    
    # Special attributes
    print(f"\n__name__: {MyClass.__name__}")
    print(f"__module__: {MyClass.__module__}")
    print(f"__bases__: {MyClass.__bases__}")
    print(f"__doc__: {MyClass.__doc__}")


def demo_callable_introspection():
    """Introspect different callable types."""
    
    print("\n\nCallable Introspection:")
    print("=" * 40)
    
    # Different types of callables
    def regular_function(x):
        return x * 2
    
    lambda_func = lambda x: x * 2
    
    class CallableClass:
        def __call__(self, x):
            return x * 2
    
    class ClassWithMethod:
        def method(self, x):
            return x * 2
    
    callable_obj = CallableClass()
    instance = ClassWithMethod()
    
    callables = [
        ("regular function", regular_function),
        ("lambda", lambda_func),
        ("callable object", callable_obj),
        ("bound method", instance.method),
        ("class", CallableClass),
    ]
    
    for name, obj in callables:
        print(f"\n{name}:")
        print(f"  callable(): {callable(obj)}")
        print(f"  type: {type(obj).__name__}")
        if hasattr(obj, '__name__'):
            print(f"  __name__: {obj.__name__}")


def demo_dynamic_creation():
    """Create functions and classes dynamically."""
    
    print("\n\nDynamic Creation:")
    print("=" * 40)
    
    # Create a function dynamically
    def make_multiplier(n):
        code = f"def multiply(x): return x * {n}"
        exec_globals = {}
        exec(code, exec_globals)
        return exec_globals['multiply']
    
    times_5 = make_multiplier(5)
    print(f"Dynamic function: times_5(3) = {times_5(3)}")
    
    # Create a class dynamically with type()
    DynamicClass = type(
        'DynamicClass',
        (object,),
        {
            'value': 42,
            'get_value': lambda self: self.value,
            '__repr__': lambda self: f"DynamicClass(value={self.value})"
        }
    )
    
    obj = DynamicClass()
    print(f"Dynamic class: {obj}")
    print(f"obj.get_value(): {obj.get_value()}")
    
    # Create a method dynamically
    def create_method(name):
        def method(self):
            return f"Method {name} called"
        method.__name__ = name
        return method
    
    MyClass = type('MyClass', (), {})
    MyClass.dynamic_method = create_method('dynamic_method')
    
    obj = MyClass()
    print(f"Dynamic method: {obj.dynamic_method()}")


def demo_sys_module():
    """Useful introspection from sys module."""
    
    print("\n\nSys Module Introspection:")
    print("=" * 40)
    
    print(f"Python version: {sys.version}")
    print(f"Platform: {sys.platform}")
    print(f"Executable: {sys.executable}")
    print(f"Path: {sys.path[:3]}...")
    print(f"Recursion limit: {sys.getrecursionlimit()}")
    print(f"Reference count of None: {sys.getrefcount(None)}")
    
    # Loaded modules
    print(f"\nLoaded modules: {len(sys.modules)}")
    print(f"Some modules: {list(sys.modules.keys())[:5]}...")
    
    # Memory info
    print(f"\nSize of int: {sys.getsizeof(0)} bytes")
    print(f"Size of empty list: {sys.getsizeof([])} bytes")
    print(f"Size of empty dict: {sys.getsizeof({})} bytes")


if __name__ == "__main__":
    demo_basic_introspection()
    demo_inspect_module()
    demo_frame_introspection()
    demo_object_attributes()
    demo_callable_introspection()
    demo_dynamic_creation()
    demo_sys_module()
