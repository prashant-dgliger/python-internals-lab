"""
Descriptors in Python
======================

Descriptors are objects that define __get__, __set__, or __delete__ methods.
They provide the mechanism behind properties, methods, staticmethod, classmethod.

Protocol:
- __get__(self, obj, type=None) -> value
- __set__(self, obj, value) -> None
- __delete__(self, obj) -> None
"""


class Verbose:
    """A simple descriptor that logs access."""
    
    def __set_name__(self, owner, name):
        self.name = name
    
    def __get__(self, obj, type=None):
        if obj is None:
            return self
        value = obj.__dict__.get(self.name)
        print(f"  Getting {self.name}: {value}")
        return value
    
    def __set__(self, obj, value):
        print(f"  Setting {self.name} to {value}")
        obj.__dict__[self.name] = value


class Validated:
    """A descriptor that validates values."""
    
    def __init__(self, validator, error_msg):
        self.validator = validator
        self.error_msg = error_msg
    
    def __set_name__(self, owner, name):
        self.name = name
    
    def __get__(self, obj, type=None):
        if obj is None:
            return self
        return obj.__dict__.get(self.name)
    
    def __set__(self, obj, value):
        if not self.validator(value):
            raise ValueError(f"{self.name}: {self.error_msg}")
        obj.__dict__[self.name] = value


def demo_basic_descriptor():
    """Demonstrate basic descriptor usage."""
    
    print("Basic Descriptor Demo:")
    print("=" * 40)
    
    class Person:
        name = Verbose()
        age = Verbose()
        
        def __init__(self, name, age):
            self.name = name
            self.age = age
    
    print("Creating person...")
    p = Person("Alice", 30)
    
    print("\nAccessing attributes...")
    _ = p.name
    _ = p.age


def demo_validated_descriptor():
    """Demonstrate validation with descriptors."""
    
    print("\n\nValidated Descriptor Demo:")
    print("=" * 40)
    
    class Product:
        name = Validated(
            lambda x: isinstance(x, str) and len(x) > 0,
            "must be a non-empty string"
        )
        price = Validated(
            lambda x: isinstance(x, (int, float)) and x >= 0,
            "must be a non-negative number"
        )
        quantity = Validated(
            lambda x: isinstance(x, int) and x >= 0,
            "must be a non-negative integer"
        )
        
        def __init__(self, name, price, quantity):
            self.name = name
            self.price = price
            self.quantity = quantity
    
    product = Product("Widget", 9.99, 100)
    print(f"Valid product: {product.name}, ${product.price}, qty: {product.quantity}")
    
    # Try invalid values
    try:
        product.price = -5
    except ValueError as e:
        print(f"Validation error: {e}")


def demo_property_as_descriptor():
    """Show that property is implemented as a descriptor."""
    
    print("\n\nProperty as Descriptor:")
    print("=" * 40)
    
    class Circle:
        def __init__(self, radius):
            self._radius = radius
        
        @property
        def radius(self):
            """Get the radius."""
            return self._radius
        
        @radius.setter
        def radius(self, value):
            if value < 0:
                raise ValueError("Radius must be non-negative")
            self._radius = value
        
        @property
        def area(self):
            """Computed property - read only."""
            import math
            return math.pi * self._radius ** 2
    
    circle = Circle(5)
    print(f"Radius: {circle.radius}")
    print(f"Area: {circle.area:.2f}")
    
    # Property is a descriptor
    print(f"\nCircle.radius is a: {type(Circle.radius)}")
    print(f"Has __get__: {hasattr(Circle.radius, '__get__')}")
    print(f"Has __set__: {hasattr(Circle.radius, '__set__')}")


def demo_method_descriptors():
    """Show how methods are descriptors."""
    
    print("\n\nMethods as Descriptors:")
    print("=" * 40)
    
    class MyClass:
        def instance_method(self):
            return "instance method"
        
        @classmethod
        def class_method(cls):
            return "class method"
        
        @staticmethod
        def static_method():
            return "static method"
    
    obj = MyClass()
    
    # Functions have __get__
    print(f"Function has __get__: {hasattr(MyClass.instance_method, '__get__')}")
    
    # Accessing through class vs instance
    print(f"\nThrough class: {MyClass.instance_method}")
    print(f"Through instance: {obj.instance_method}")
    
    # How binding works
    print(f"\nBound method: {obj.instance_method}")
    print(f"Underlying function: {obj.instance_method.__func__}")
    print(f"Bound to: {obj.instance_method.__self__}")


if __name__ == "__main__":
    demo_basic_descriptor()
    demo_validated_descriptor()
    demo_property_as_descriptor()
    demo_method_descriptors()
