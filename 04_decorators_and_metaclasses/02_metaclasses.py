"""
Metaclasses in Python
=====================

Metaclasses are the "classes of classes". They control class creation.

- type is the default metaclass
- Classes are instances of their metaclass
- Metaclasses can customize class creation

Use cases:
- API frameworks (Django models, SQLAlchemy)
- Abstract base classes
- Singleton pattern
- Automatic registration
"""


def demo_classes_are_objects():
    """Classes themselves are objects, instances of type."""
    
    print("Classes are Objects:")
    print("=" * 40)
    
    class MyClass:
        pass
    
    obj = MyClass()
    
    print(f"obj is instance of MyClass: {isinstance(obj, MyClass)}")
    print(f"MyClass is instance of type: {isinstance(MyClass, type)}")
    print(f"type is instance of type: {isinstance(type, type)}")
    
    print(f"\ntype(obj): {type(obj)}")
    print(f"type(MyClass): {type(MyClass)}")
    print(f"type(type): {type(type)}")


def demo_type_as_class_factory():
    """type() can create classes dynamically."""
    
    print("\n\ntype() as Class Factory:")
    print("=" * 40)
    
    # Normal class definition
    class Dog:
        species = "Canis familiaris"
        
        def bark(self):
            return "Woof!"
    
    # Equivalent using type()
    def bark(self):
        return "Woof!"
    
    DogDynamic = type(
        'DogDynamic',           # class name
        (object,),               # base classes (tuple)
        {                        # class attributes/methods
            'species': 'Canis familiaris',
            'bark': bark
        }
    )
    
    dog1 = Dog()
    dog2 = DogDynamic()
    
    print(f"Dog().bark(): {dog1.bark()}")
    print(f"DogDynamic().bark(): {dog2.bark()}")
    print(f"Both are equivalent: {Dog.species == DogDynamic.species}")


def demo_simple_metaclass():
    """Create a simple custom metaclass."""
    
    print("\n\nSimple Metaclass:")
    print("=" * 40)
    
    class MyMeta(type):
        def __new__(mcs, name, bases, namespace):
            print(f"  Creating class: {name}")
            print(f"  Bases: {bases}")
            print(f"  Namespace keys: {list(namespace.keys())}")
            
            # Add a custom attribute
            namespace['_created_by'] = 'MyMeta'
            
            return super().__new__(mcs, name, bases, namespace)
    
    class MyClass(metaclass=MyMeta):
        x = 10
        
        def method(self):
            pass
    
    print(f"\nMyClass._created_by: {MyClass._created_by}")


def demo_metaclass_use_cases():
    """Practical metaclass use cases."""
    
    print("\n\nMetaclass Use Cases:")
    print("=" * 40)
    
    # 1. Automatic method registration
    class PluginMeta(type):
        plugins = {}
        
        def __new__(mcs, name, bases, namespace):
            cls = super().__new__(mcs, name, bases, namespace)
            if name != 'PluginBase':
                mcs.plugins[name] = cls
            return cls
    
    class PluginBase(metaclass=PluginMeta):
        pass
    
    class AudioPlugin(PluginBase):
        pass
    
    class VideoPlugin(PluginBase):
        pass
    
    print("Plugin Registration:")
    print(f"  Registered plugins: {list(PluginMeta.plugins.keys())}")
    
    # 2. Singleton pattern
    class SingletonMeta(type):
        _instances = {}
        
        def __call__(cls, *args, **kwargs):
            if cls not in cls._instances:
                cls._instances[cls] = super().__call__(*args, **kwargs)
            return cls._instances[cls]
    
    class Database(metaclass=SingletonMeta):
        def __init__(self):
            print("  Initializing Database...")
    
    print("\nSingleton Pattern:")
    db1 = Database()
    db2 = Database()
    print(f"  Same instance: {db1 is db2}")


def demo_metaclass_vs_class_decorators():
    """Compare metaclasses with class decorators."""
    
    print("\n\nMetaclass vs Class Decorator:")
    print("=" * 40)
    
    # Class decorator approach
    def add_repr(cls):
        def __repr__(self):
            attrs = ', '.join(f'{k}={v!r}' for k, v in self.__dict__.items())
            return f'{cls.__name__}({attrs})'
        cls.__repr__ = __repr__
        return cls
    
    @add_repr
    class PersonDecorated:
        def __init__(self, name, age):
            self.name = name
            self.age = age
    
    # Metaclass approach
    class AutoReprMeta(type):
        def __new__(mcs, name, bases, namespace):
            def __repr__(self):
                attrs = ', '.join(f'{k}={v!r}' for k, v in self.__dict__.items())
                return f'{name}({attrs})'
            namespace['__repr__'] = __repr__
            return super().__new__(mcs, name, bases, namespace)
    
    class PersonMeta(metaclass=AutoReprMeta):
        def __init__(self, name, age):
            self.name = name
            self.age = age
    
    p1 = PersonDecorated("Alice", 30)
    p2 = PersonMeta("Bob", 25)
    
    print(f"With decorator: {p1}")
    print(f"With metaclass: {p2}")
    
    print("\nWhen to use each:")
    print("  Decorator: Simple modifications, one-time use")
    print("  Metaclass: Complex behavior, inheritance needed")


def demo_init_subclass():
    """__init_subclass__ is a simpler alternative to metaclasses."""
    
    print("\n\n__init_subclass__ (Python 3.6+):")
    print("=" * 40)
    
    class Validator:
        required_attrs = []
        
        def __init_subclass__(cls, required=None, **kwargs):
            super().__init_subclass__(**kwargs)
            if required:
                cls.required_attrs = required
                print(f"  {cls.__name__} requires: {required}")
    
    class User(Validator, required=['name', 'email']):
        pass
    
    class Admin(User, required=['name', 'email', 'role']):
        pass
    
    print(f"\nUser.required_attrs: {User.required_attrs}")
    print(f"Admin.required_attrs: {Admin.required_attrs}")


if __name__ == "__main__":
    demo_classes_are_objects()
    demo_type_as_class_factory()
    demo_simple_metaclass()
    demo_metaclass_use_cases()
    demo_metaclass_vs_class_decorators()
    demo_init_subclass()
