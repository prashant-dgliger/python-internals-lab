"""
Python Object Model - Types and Classes
========================================

Everything in Python is an object. Understanding the object model
is fundamental to understanding Python internals.

Key concepts:
- type(): Get the type of an object
- isinstance(): Check if object is instance of a type
- issubclass(): Check class inheritance
- __class__: The class attribute
"""


def demo_everything_is_object():
    """Demonstrate that everything in Python is an object."""
    
    print("Everything is an Object:")
    print("=" * 40)
    
    # Functions are objects
    def my_function():
        pass
    
    print(f"Function type: {type(my_function)}")
    print(f"Function has __name__: {my_function.__name__}")
    
    # Classes are objects
    class MyClass:
        pass
    
    print(f"Class type: {type(MyClass)}")
    print(f"Class is object? {isinstance(MyClass, object)}")
    
    # Even types are objects
    print(f"Type of int: {type(int)}")
    print(f"Type of type: {type(type)}")
    
    # Modules are objects
    import sys
    print(f"Module type: {type(sys)}")


def demo_type_hierarchy():
    """Explore Python's type hierarchy."""
    
    print("\n\nType Hierarchy:")
    print("=" * 40)
    
    class Animal:
        pass
    
    class Dog(Animal):
        pass
    
    dog = Dog()
    
    # Method Resolution Order (MRO)
    print(f"Dog MRO: {Dog.__mro__}")
    
    # isinstance checks
    print(f"\ndog is Dog: {isinstance(dog, Dog)}")
    print(f"dog is Animal: {isinstance(dog, Animal)}")
    print(f"dog is object: {isinstance(dog, object)}")
    
    # issubclass checks
    print(f"\nDog subclass of Animal: {issubclass(Dog, Animal)}")
    print(f"Dog subclass of object: {issubclass(Dog, object)}")
    
    # __bases__ shows direct parent classes
    print(f"\nDog.__bases__: {Dog.__bases__}")
    print(f"Animal.__bases__: {Animal.__bases__}")


def demo_object_attributes():
    """Explore object attributes and __dict__."""
    
    print("\n\nObject Attributes and __dict__:")
    print("=" * 40)
    
    class Person:
        species = "Homo sapiens"  # Class attribute
        
        def __init__(self, name, age):
            self.name = name  # Instance attribute
            self.age = age
    
    person = Person("Alice", 30)
    
    # Instance __dict__ vs Class __dict__
    print(f"Instance __dict__: {person.__dict__}")
    print(f"Class __dict__ keys: {list(Person.__dict__.keys())}")
    
    # Attribute lookup order
    print(f"\nperson.name: {person.name}")  # From instance
    print(f"person.species: {person.species}")  # From class
    
    # Dynamic attribute addition
    person.email = "alice@example.com"
    print(f"\nAfter adding email: {person.__dict__}")


def demo_slots():
    """
    __slots__ restricts attributes and saves memory.
    Useful for classes with many instances.
    """
    
    print("\n\n__slots__ for Memory Optimization:")
    print("=" * 40)
    
    import sys
    
    class PointWithDict:
        def __init__(self, x, y):
            self.x = x
            self.y = y
    
    class PointWithSlots:
        __slots__ = ['x', 'y']
        
        def __init__(self, x, y):
            self.x = x
            self.y = y
    
    p1 = PointWithDict(1, 2)
    p2 = PointWithSlots(1, 2)
    
    print(f"With __dict__ size: {sys.getsizeof(p1) + sys.getsizeof(p1.__dict__)}")
    print(f"With __slots__ size: {sys.getsizeof(p2)}")
    
    # Slots don't have __dict__
    print(f"\nPointWithDict has __dict__: {hasattr(p1, '__dict__')}")
    print(f"PointWithSlots has __dict__: {hasattr(p2, '__dict__')}")
    
    # Can't add new attributes to slotted class
    try:
        p2.z = 3
    except AttributeError as e:
        print(f"\nCan't add attribute to slotted class: {e}")


if __name__ == "__main__":
    demo_everything_is_object()
    demo_type_hierarchy()
    demo_object_attributes()
    demo_slots()
