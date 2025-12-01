"""
String Interning in Python
==========================

String interning is an optimization where Python reuses immutable
string objects instead of creating new ones.
"""

import sys


def demo_what_is_interning():
    """Explain string interning concept."""
    
    print("=" * 60)
    print("WHAT IS STRING INTERNING?")
    print("=" * 60)
    
    print("""
String interning is an OPTIMIZATION technique where:
• Python maintains a pool of unique string objects
• When a string is "interned", it's stored in this pool
• Future references to the same string reuse the pooled object

┌─────────────────────────────────────────────────────────────┐
│               STRING INTERN POOL                             │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│   "hello" ──┐                                               │
│             │    ┌─────────────────┐                        │
│   a ───────────▶ │  String Object  │                        │
│             │    │  "hello"        │                        │
│   b ───────────▶ │  refcount = 2+  │                        │
│             │    └─────────────────┘                        │
│   "hello" ──┘                                               │
│                                                              │
└─────────────────────────────────────────────────────────────┘

BENEFITS:
─────────
• Memory savings: One copy instead of many
• Fast comparisons: Can use pointer comparison (is) vs value (==)
• Speed improvement for dictionary lookups (string keys)
""")


def demo_automatic_interning():
    """Show what strings are automatically interned."""
    
    print("\n" + "=" * 60)
    print("AUTOMATIC STRING INTERNING")
    print("=" * 60)
    
    print("""
Python AUTOMATICALLY interns these strings:
• String literals at compile time
• Strings that look like identifiers (letters, digits, underscore)
• Dictionary keys
• Module, class, function, and variable names
""")
    
    # Identifier-like strings ARE interned
    print("\n1. Identifier-like strings (auto-interned):")
    a = "hello"
    b = "hello"
    print(f"   a = 'hello', b = 'hello'")
    print(f"   id(a) = {id(a)}")
    print(f"   id(b) = {id(b)}")
    print(f"   a is b: {a is b} ✓")
    
    # Strings with spaces NOT auto-interned
    print("\n2. Strings with spaces (NOT auto-interned at runtime):")
    c = "hello world"
    d = "hello world"
    # Note: In REPL this may be interned, but concatenation shows truth
    e = "hello" + " " + "world"
    print(f"   c = 'hello world' (literal)")
    print(f"   e = 'hello' + ' ' + 'world' (runtime)")
    print(f"   id(c) = {id(c)}")
    print(f"   id(e) = {id(e)}")
    print(f"   c is e: {c is e}")
    
    # Single characters ARE interned (like small integers)
    print("\n3. Single characters (always interned):")
    f = "a"
    g = chr(97)  # 'a'
    print(f"   f = 'a', g = chr(97)")
    print(f"   f is g: {f is g} ✓")


def demo_manual_interning():
    """Show how to manually intern strings."""
    
    print("\n" + "=" * 60)
    print("MANUAL STRING INTERNING")
    print("=" * 60)
    
    print("""
Use sys.intern() to manually intern a string:
• Returns the interned version
• Same string in pool → returns pooled version
• Different string → adds to pool and returns it
""")
    
    # Create strings that won't be auto-interned
    s1 = "hello world 123!"
    s2 = "hello world 123!"
    
    print("\nBefore interning:")
    print(f"  s1 = 'hello world 123!'")
    print(f"  s2 = 'hello world 123!'")
    print(f"  s1 is s2: {s1 is s2}")
    
    # Manually intern
    s1_interned = sys.intern(s1)
    s2_interned = sys.intern(s2)
    
    print("\nAfter interning:")
    print(f"  s1_interned = sys.intern(s1)")
    print(f"  s2_interned = sys.intern(s2)")
    print(f"  s1_interned is s2_interned: {s1_interned is s2_interned} ✓")
    print(f"  Same object: id = {id(s1_interned)}")


def demo_interning_benefits():
    """Show performance benefits of interning."""
    
    print("\n" + "=" * 60)
    print("PERFORMANCE BENEFITS")
    print("=" * 60)
    
    import timeit
    
    # Create non-interned strings
    s1 = "a" * 1000
    s2 = "a" * 1000
    
    print("\nComparison speed (1000-char strings):")
    
    # Value comparison (must check each char in worst case)
    time_eq = timeit.timeit(lambda: s1 == s2, number=1000000)
    print(f"  s1 == s2: {time_eq:.4f} seconds")
    
    # Now with interned strings
    s1_int = sys.intern(s1)
    s2_int = sys.intern(s2)
    
    # Identity comparison (just pointer comparison)
    time_is = timeit.timeit(lambda: s1_int is s2_int, number=1000000)
    print(f"  s1 is s2 (interned): {time_is:.4f} seconds")
    print(f"  Speedup: {time_eq/time_is:.1f}x faster!")
    
    print("""
Note: '==' on interned strings is ALSO fast because:
Python optimizes: first checks identity, then value.
But 'is' is even faster (single pointer comparison).
""")


def demo_interning_use_cases():
    """Show practical use cases for string interning."""
    
    print("\n" + "=" * 60)
    print("WHEN TO USE STRING INTERNING")
    print("=" * 60)
    
    print("""
GOOD USE CASES:
───────────────
✓ Processing large datasets with repeated string values
✓ Dictionary keys that are frequently accessed
✓ Symbol tables in compilers/interpreters
✓ Parsing files with repeated patterns
✓ Configuration keys

EXAMPLE - Processing log files:
""")
    
    # Simulating log processing
    log_entries = [
        {"level": "INFO", "msg": "Starting"},
        {"level": "DEBUG", "msg": "Processing"},
        {"level": "INFO", "msg": "Complete"},
        {"level": "DEBUG", "msg": "Checking"},
        {"level": "INFO", "msg": "Done"},
    ] * 1000  # 5000 entries
    
    print("  Without interning:")
    levels_no_intern = [entry["level"] for entry in log_entries]
    unique_ids = len(set(id(x) for x in levels_no_intern if x == "INFO"))
    print(f"    'INFO' string objects created: {unique_ids}")
    
    print("\n  With interning:")
    levels_interned = [sys.intern(entry["level"]) for entry in log_entries]
    unique_ids = len(set(id(x) for x in levels_interned if x == "INFO"))
    print(f"    'INFO' string objects: {unique_ids} (reused!)")


def demo_interning_warnings():
    """Important caveats about string interning."""
    
    print("\n" + "=" * 60)
    print("IMPORTANT CAVEATS")
    print("=" * 60)
    
    print("""
⚠️  WARNING: Don't rely on automatic interning behavior!

The rules for automatic interning are:
• Implementation-dependent (CPython specific)
• Version-dependent (may change between versions)
• Not guaranteed by Python specification

ALWAYS use '==' for string comparison!
Only use 'is' when you EXPLICITLY intern both strings.
""")
    
    # Demonstrate unreliable auto-interning
    print("\nExample of unreliable auto-interning:")
    
    a = "hello"
    b = "hello"
    print(f"  'hello' is 'hello': {a is b} (usually True, not guaranteed)")
    
    # This might or might not be interned depending on version
    c = "hello!"
    d = "hello!"
    print(f"  'hello!' is 'hello!': {c is d} (may vary!)")
    
    # Runtime string creation
    e = "".join(['h', 'e', 'l', 'l', 'o'])
    print(f"  ''.join(['h','e','l','l','o']) is 'hello': {e is a}")


def demo_memory_impact():
    """Show memory impact of interning."""
    
    print("\n" + "=" * 60)
    print("MEMORY IMPACT")
    print("=" * 60)
    
    # Many duplicate strings
    print("\nCreating 10,000 strings:")
    
    # Without interning (each is separate object in memory)
    non_interned = ["user_" + str(i % 100) for i in range(10000)]
    # Count unique object ids
    unique_without = len(set(id(s) for s in non_interned))
    
    # With interning (reuses objects)
    interned = [sys.intern("user_" + str(i % 100)) for i in range(10000)]
    unique_with = len(set(id(s) for s in interned))
    
    print(f"  Without interning: {unique_without} unique string objects")
    print(f"  With interning: {unique_with} unique string objects")
    print(f"  Memory saved: {unique_without - unique_with} fewer objects!")


def demo_facts_to_remember():
    """Key facts about string interning."""
    
    print("\n" + "=" * 60)
    print("KEY FACTS TO REMEMBER")
    print("=" * 60)
    
    print("""
📌 WHAT IS INTERNED:
• Compile-time string literals
• Identifier-like strings (letters, digits, underscore)
• Single characters
• Dictionary keys

📌 HOW TO INTERN:
• Use sys.intern(string)
• Returns the interned version
• Same content → same object

📌 BENEFITS:
• Memory savings (one copy vs many)
• Fast comparison (pointer vs value)
• Faster dict lookups (string keys)

📌 RULES:
• Always use '==' for string comparison
• Only use 'is' for explicitly interned strings
• Auto-interning is CPython implementation detail
• Don't rely on automatic interning behavior

📌 SIMILAR TO:
• Small integer caching (-5 to 256)
• Both are object reuse optimizations
• Both are implementation details, not guarantees
""")


if __name__ == "__main__":
    demo_what_is_interning()
    demo_automatic_interning()
    demo_manual_interning()
    demo_interning_benefits()
    demo_interning_use_cases()
    demo_interning_warnings()
    demo_memory_impact()
    demo_facts_to_remember()
