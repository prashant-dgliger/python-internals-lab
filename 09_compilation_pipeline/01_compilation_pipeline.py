"""
Python Compilation Pipeline
===========================

Python is often called "interpreted" but it actually compiles source code
to bytecode first, then interprets the bytecode.

Compilation Pipeline:
1. Source Code (.py) → Lexer (Tokenizer)
2. Tokens → Parser (AST Builder)
3. AST → Compiler (Bytecode Generator)
4. Bytecode → PVM (Python Virtual Machine)
"""

import ast
import dis
import tokenize
import io
import py_compile
import sys


def demo_tokenization():
    """
    Step 1: Lexical Analysis (Tokenization)
    
    The lexer breaks source code into tokens:
    - NAME: identifiers (variable names, function names)
    - NUMBER: numeric literals
    - STRING: string literals
    - OP: operators (+, -, *, etc.)
    - NEWLINE, INDENT, DEDENT: structure tokens
    """
    
    print("=" * 60)
    print("STEP 1: TOKENIZATION (Lexical Analysis)")
    print("=" * 60)
    
    source_code = """
def greet(name):
    message = "Hello, " + name
    return message
"""
    
    print(f"Source Code:\n{source_code}")
    print("Tokens:")
    print("-" * 40)
    
    tokens = tokenize.generate_tokens(io.StringIO(source_code).readline)
    for tok in tokens:
        if tok.type not in (tokenize.ENCODING, tokenize.ENDMARKER, tokenize.NL):
            print(f"  {tokenize.tok_name[tok.type]:10} : {tok.string!r:20} (line {tok.start[0]})")


def demo_ast_parsing():
    """
    Step 2: Parsing (Abstract Syntax Tree)
    
    The parser takes tokens and builds an AST (Abstract Syntax Tree).
    AST represents the hierarchical structure of the code.
    """
    
    print("\n" + "=" * 60)
    print("STEP 2: PARSING (AST Generation)")
    print("=" * 60)
    
    source_code = """
x = 10
y = x + 5
print(y)
"""
    
    print(f"Source Code:\n{source_code}")
    print("AST Dump:")
    print("-" * 40)
    
    tree = ast.parse(source_code)
    print(ast.dump(tree, indent=2))
    
    # Walk through AST nodes
    print("\nAST Node Types Found:")
    for node in ast.walk(tree):
        print(f"  - {node.__class__.__name__}")


def demo_bytecode_compilation():
    """
    Step 3: Bytecode Compilation
    
    The compiler transforms AST into bytecode instructions.
    Bytecode is a low-level, platform-independent representation.
    """
    
    print("\n" + "=" * 60)
    print("STEP 3: BYTECODE COMPILATION")
    print("=" * 60)
    
    source_code = "result = 2 + 3 * 4"
    
    print(f"Source Code: {source_code}")
    print("\nCompilation Steps:")
    print("-" * 40)
    
    # Compile to code object
    code_obj = compile(source_code, "<string>", "exec")
    
    print(f"1. Code object created: {code_obj}")
    print(f"2. Bytecode (raw): {code_obj.co_code[:20]}...")
    print(f"3. Constants: {code_obj.co_consts}")
    print(f"4. Names: {code_obj.co_names}")
    
    print("\nDisassembled Bytecode:")
    dis.dis(code_obj)


def demo_pyc_files():
    """
    Step 4: Bytecode Caching (.pyc files)
    
    Python caches compiled bytecode in __pycache__ directories
    to speed up subsequent imports.
    
    .pyc file format:
    - Magic number (Python version identifier)
    - Timestamp/hash of source file
    - Marshalled code object
    """
    
    print("\n" + "=" * 60)
    print("STEP 4: BYTECODE CACHING (.pyc files)")
    print("=" * 60)
    
    print("""
.pyc File Structure:
├── Magic Number (4 bytes) - Python version identifier
├── Bit Field (4 bytes) - PEP 552 flags
├── Timestamp/Hash (8 bytes) - Source modification check
└── Marshalled Code Object - Serialized bytecode

Location: __pycache__/module.cpython-{version}.pyc
""")
    
    # Show the magic number for current Python version
    import importlib.util
    print(f"Current Python: {sys.version}")
    print(f"Magic Number Tag: cpython-{sys.version_info.major}{sys.version_info.minor}")


def demo_execution():
    """
    Step 5: Execution (Python Virtual Machine)
    
    The PVM (Python Virtual Machine) is a stack-based interpreter
    that executes bytecode instructions.
    """
    
    print("\n" + "=" * 60)
    print("STEP 5: EXECUTION (Python Virtual Machine)")
    print("=" * 60)
    
    print("""
PVM Execution Model:
┌─────────────────────────────────────────────┐
│              Python Virtual Machine          │
├─────────────────────────────────────────────┤
│  ┌─────────┐  ┌─────────┐  ┌─────────────┐ │
│  │  Stack  │  │ Locals  │  │   Globals   │ │
│  │  Frame  │  │  Dict   │  │    Dict     │ │
│  └─────────┘  └─────────┘  └─────────────┘ │
│                    │                         │
│         Bytecode Interpreter Loop            │
│    (fetch → decode → execute → repeat)       │
└─────────────────────────────────────────────┘
""")
    
    def example_function(a, b):
        c = a + b
        return c * 2
    
    # Show how the stack-based VM works
    print("Example: example_function(3, 4)")
    print("\nBytecode with stack simulation:")
    dis.dis(example_function)
    
    print("""
Stack Evolution for 'c = a + b; return c * 2':
  LOAD_FAST a      → Stack: [3]
  LOAD_FAST b      → Stack: [3, 4]
  BINARY_ADD       → Stack: [7]        # a + b
  STORE_FAST c     → Stack: []         # c = 7
  LOAD_FAST c      → Stack: [7]
  LOAD_CONST 2     → Stack: [7, 2]
  BINARY_MULTIPLY  → Stack: [14]       # c * 2
  RETURN_VALUE     → Returns 14
""")


def demo_full_pipeline():
    """
    Complete pipeline demonstration.
    """
    
    print("\n" + "=" * 60)
    print("COMPLETE COMPILATION PIPELINE SUMMARY")
    print("=" * 60)
    
    print("""
┌────────────────┐
│  Source Code   │  (.py file)
│    def foo():  │
│      return 1  │
└───────┬────────┘
        │ Tokenizer (Lexer)
        ▼
┌────────────────┐
│    Tokens      │  NAME 'def', NAME 'foo', OP '(', ...
└───────┬────────┘
        │ Parser
        ▼
┌────────────────┐
│      AST       │  FunctionDef(name='foo', ...)
│ (Abstract      │
│  Syntax Tree)  │
└───────┬────────┘
        │ Compiler
        ▼
┌────────────────┐
│   Bytecode     │  LOAD_CONST 1, RETURN_VALUE
│ (Code Object)  │
└───────┬────────┘
        │ Cache (optional)
        ▼
┌────────────────┐
│   .pyc File    │  __pycache__/module.cpython-XX.pyc
└───────┬────────┘
        │ PVM (Python Virtual Machine)
        ▼
┌────────────────┐
│   Execution    │  Stack-based bytecode interpreter
└────────────────┘

Key Facts:
• Python compiles to bytecode, NOT machine code
• Bytecode is platform-independent
• .pyc files cache bytecode for faster imports
• PVM uses a stack-based execution model
• Each function has its own code object
• Each call creates a new frame object
""")


if __name__ == "__main__":
    demo_tokenization()
    demo_ast_parsing()
    demo_bytecode_compilation()
    demo_pyc_files()
    demo_execution()
    demo_full_pipeline()
