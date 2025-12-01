"""
OOP Relationships: Inheritance, Composition, and Aggregation
=============================================================

Understanding these relationships is fundamental to good OOP design.
Each has its place and trade-offs.
"""


def demo_inheritance():
    """Demonstrate inheritance (IS-A relationship)."""
    
    print("=" * 60)
    print("INHERITANCE (IS-A Relationship)")
    print("=" * 60)
    
    class Animal:
        def __init__(self, name):
            self.name = name
        
        def speak(self):
            raise NotImplementedError
        
        def eat(self):
            return f"{self.name} is eating"
    
    class Dog(Animal):  # Dog IS-A Animal
        def speak(self):
            return f"{self.name} says Woof!"
    
    class Cat(Animal):  # Cat IS-A Animal
        def speak(self):
            return f"{self.name} says Meow!"
    
    # Usage
    dog = Dog("Buddy")
    cat = Cat("Whiskers")
    
    print(f"Dog: {dog.speak()}")
    print(f"Cat: {cat.speak()}")
    print(f"Dog eating: {dog.eat()}")
    
    print(f"\nisinstance(dog, Animal): {isinstance(dog, Animal)}")
    print(f"Dog.__bases__: {Dog.__bases__}")
    print(f"Dog.__mro__: {[c.__name__ for c in Dog.__mro__]}")
    
    print("""
INHERITANCE CHARACTERISTICS:
────────────────────────────
• IS-A relationship: Dog IS-A Animal
• Subclass inherits all methods and attributes
• Subclass can override parent methods
• Tight coupling between parent and child
• Changes to parent affect all children
• Use for: True "is-a" relationships
""")


def demo_composition():
    """Demonstrate composition (HAS-A relationship with ownership)."""
    
    print("\n" + "=" * 60)
    print("COMPOSITION (HAS-A with Ownership)")
    print("=" * 60)
    
    class Engine:
        def __init__(self, horsepower):
            self.horsepower = horsepower
        
        def start(self):
            return "Engine started"
        
        def stop(self):
            return "Engine stopped"
    
    class Wheel:
        def __init__(self, size):
            self.size = size
        
        def rotate(self):
            return f"Wheel ({self.size}) rotating"
    
    class Car:
        def __init__(self, model):
            self.model = model
            # Car CREATES and OWNS these objects (composition)
            # They're created inside and don't exist without the car
            self._engine = Engine(200)  # Created internally
            self._wheels = [Wheel(17) for _ in range(4)]  # Created internally
        
        def start(self):
            return f"{self.model}: {self._engine.start()}"
        
        def drive(self):
            wheel_status = self._wheels[0].rotate()
            return f"{self.model} driving - {wheel_status}"
    
    # When Car is created, Engine and Wheels are created
    # When Car is destroyed, Engine and Wheels are destroyed
    car = Car("Tesla Model 3")
    print(f"{car.start()}")
    print(f"{car.drive()}")
    
    print("""
COMPOSITION CHARACTERISTICS:
────────────────────────────
• Strong HAS-A relationship with OWNERSHIP
• Child objects are CREATED BY the parent
• Child objects DON'T EXIST without parent
• Child lifecycle tied to parent lifecycle
• Parent controls child creation and destruction
• Use for: Parts that are integral to the whole
• Example: Car HAS-A Engine (engine dies with car)
""")


def demo_aggregation():
    """Demonstrate aggregation (HAS-A without ownership)."""
    
    print("\n" + "=" * 60)
    print("AGGREGATION (HAS-A without Ownership)")
    print("=" * 60)
    
    class Professor:
        def __init__(self, name, specialty):
            self.name = name
            self.specialty = specialty
        
        def teach(self):
            return f"Prof. {self.name} teaching {self.specialty}"
    
    class Student:
        def __init__(self, name):
            self.name = name
        
        def study(self):
            return f"{self.name} is studying"
    
    class Department:
        def __init__(self, name):
            self.name = name
            self.professors = []  # Aggregation - doesn't own professors
            self.students = []    # Aggregation - doesn't own students
        
        def add_professor(self, professor):
            # Professor PASSED IN, not created here
            self.professors.append(professor)
        
        def add_student(self, student):
            # Student PASSED IN, not created here
            self.students.append(student)
        
        def list_members(self):
            return {
                'professors': [p.name for p in self.professors],
                'students': [s.name for s in self.students]
            }
    
    # Objects created INDEPENDENTLY
    prof1 = Professor("Smith", "Physics")
    prof2 = Professor("Jones", "Math")
    student1 = Student("Alice")
    student2 = Student("Bob")
    
    # Department uses existing objects (doesn't create them)
    physics_dept = Department("Physics")
    physics_dept.add_professor(prof1)
    physics_dept.add_student(student1)
    physics_dept.add_student(student2)
    
    print(f"Department: {physics_dept.name}")
    print(f"Members: {physics_dept.list_members()}")
    
    # If department is deleted, professors and students still exist
    del physics_dept
    print(f"\nAfter deleting department:")
    print(f"Professor still exists: {prof1.teach()}")
    print(f"Student still exists: {student1.study()}")
    
    print("""
AGGREGATION CHARACTERISTICS:
────────────────────────────
• Weak HAS-A relationship WITHOUT ownership
• Child objects PASSED IN, not created
• Child objects CAN EXIST without parent
• Independent lifecycles
• Parent holds reference but doesn't control lifecycle
• Use for: Collections of independent objects
• Example: Department HAS Professors (professors outlive department)
""")


def demo_comparison():
    """Compare all three relationships."""
    
    print("\n" + "=" * 60)
    print("COMPARISON: INHERITANCE vs COMPOSITION vs AGGREGATION")
    print("=" * 60)
    
    print("""
┌─────────────────┬──────────────────────────────────────────────────────────┐
│ Aspect          │ Inheritance      │ Composition       │ Aggregation      │
├─────────────────┼──────────────────┼───────────────────┼──────────────────┤
│ Relationship    │ IS-A             │ HAS-A (strong)    │ HAS-A (weak)     │
│ Coupling        │ Tight            │ Moderate          │ Loose            │
│ Ownership       │ N/A              │ Yes (creates)     │ No (references)  │
│ Lifecycle       │ Shared           │ Dependent         │ Independent      │
│ Reusability     │ Limited          │ High              │ High             │
│ Flexibility     │ Low              │ High              │ High             │
└─────────────────┴──────────────────┴───────────────────┴──────────────────┘

WHEN TO USE WHAT:
─────────────────
INHERITANCE when:
  ✓ True "is-a" relationship exists
  ✓ Subclass is a specialization
  ✓ Liskov Substitution Principle applies
  ✗ Avoid for code reuse only

COMPOSITION when:
  ✓ Object is made of other objects
  ✓ Parts don't make sense alone
  ✓ Want to hide complexity
  ✓ Need strong encapsulation

AGGREGATION when:
  ✓ Object uses other objects
  ✓ Parts have independent existence
  ✓ Shared objects across containers
  ✓ Need loose coupling
""")


def demo_favor_composition():
    """Show why composition is often preferred over inheritance."""
    
    print("\n" + "=" * 60)
    print("FAVOR COMPOSITION OVER INHERITANCE")
    print("=" * 60)
    
    print("""
"Favor composition over inheritance" - Gang of Four

PROBLEMS WITH INHERITANCE:
──────────────────────────
1. FRAGILE BASE CLASS PROBLEM
   • Changes to parent can break children
   • Hard to predict effects of modifications
   
2. TIGHT COUPLING
   • Child knows about parent internals
   • Hard to change parent implementation

3. INFLEXIBILITY
   • Single inheritance limits options
   • Can't change behavior at runtime

4. BREAKS ENCAPSULATION
   • Protected members visible to subclass
   • Implementation details exposed

COMPOSITION ADVANTAGES:
───────────────────────
1. LOOSE COUPLING
   • Components interact through interfaces
   • Easy to swap implementations

2. FLEXIBILITY
   • Can compose multiple behaviors
   • Change behavior at runtime

3. BETTER ENCAPSULATION
   • Implementation hidden
   • Clear interface boundaries

4. TESTABILITY
   • Easy to mock components
   • Test in isolation
""")
    
    # Example: Composition allows runtime flexibility
    class Walker:
        def move(self):
            return "Walking"
    
    class Flyer:
        def move(self):
            return "Flying"
    
    class Animal:
        def __init__(self, name, movement_strategy):
            self.name = name
            self._mover = movement_strategy  # Inject behavior
        
        def move(self):
            return f"{self.name} is {self._mover.move()}"
    
    # Change behavior by changing component
    bird = Animal("Bird", Flyer())
    dog = Animal("Dog", Walker())
    
    print("\nComposition allows flexibility:")
    print(f"  {bird.move()}")
    print(f"  {dog.move()}")
    
    # Can even change at runtime!
    dog._mover = Flyer()  # Dog got magic wings!
    print(f"  After change: {dog.move()}")


def demo_real_world_examples():
    """Real-world examples of each pattern."""
    
    print("\n" + "=" * 60)
    print("REAL-WORLD EXAMPLES")
    print("=" * 60)
    
    print("""
INHERITANCE EXAMPLES:
─────────────────────
• Exception hierarchy: ValueError IS-A Exception
• GUI widgets: Button IS-A Widget
• Django models: MyModel IS-A models.Model

COMPOSITION EXAMPLES:
─────────────────────
• Car HAS-A Engine (engine created with car)
• Computer HAS-A CPU (cpu dies with computer)
• Game Character HAS-A HealthBar

AGGREGATION EXAMPLES:
─────────────────────
• Team HAS Players (players can change teams)
• Library HAS Books (books exist independently)
• Course HAS Students (students take many courses)
""")


def demo_oop_relationships_facts():
    """Key facts about OOP relationships."""
    
    print("\n" + "=" * 60)
    print("KEY FACTS TO REMEMBER")
    print("=" * 60)
    
    print("""
📌 OOP RELATIONSHIPS FACTS:

1. INHERITANCE (IS-A)
   • Subclass inherits from superclass
   • isinstance() returns True for parent types
   • Creates type hierarchy
   • Tightly coupled

2. COMPOSITION (HAS-A, strong)
   • Parent CREATES and OWNS child
   • Child destroyed when parent destroyed
   • Child is part of parent
   • Created INSIDE parent

3. AGGREGATION (HAS-A, weak)  
   • Parent USES child but doesn't own
   • Child exists independently
   • Child passed to parent
   • Created OUTSIDE parent

4. DESIGN PRINCIPLES
   • Favor composition over inheritance
   • Use inheritance for "is-a" only
   • Use composition for "has-a"
   • Keep inheritance hierarchies shallow

5. CODE SMELLS
   • Deep inheritance hierarchies
   • Inheriting just for code reuse
   • Overriding many parent methods
   • Multiple inheritance complexity

6. PYTHON SPECIFICS
   • Multiple inheritance supported
   • MRO (Method Resolution Order) via C3
   • Mixin pattern common
   • Duck typing reduces need for inheritance
""")


if __name__ == "__main__":
    demo_inheritance()
    demo_composition()
    demo_aggregation()
    demo_comparison()
    demo_favor_composition()
    demo_real_world_examples()
    demo_oop_relationships_facts()
