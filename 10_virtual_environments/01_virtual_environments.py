"""
Virtual Environments in Python
==============================

A virtual environment is an isolated Python installation that allows
you to manage dependencies separately for different projects.
"""

import sys
import os
import sysconfig


def demo_what_is_venv():
    """Explain what a virtual environment is."""
    
    print("=" * 60)
    print("WHAT IS A VIRTUAL ENVIRONMENT?")
    print("=" * 60)
    
    print("""
A virtual environment is:
• An ISOLATED Python environment
• Contains its own Python interpreter (or symlink)
• Has its own site-packages directory
• Has its own pip for package management

WHY USE VIRTUAL ENVIRONMENTS?
────────────────────────────────
1. Dependency Isolation
   • Project A needs Django 3.0
   • Project B needs Django 4.0
   • Both can coexist in separate venvs

2. Reproducibility
   • Exact versions can be frozen (pip freeze)
   • requirements.txt for sharing dependencies

3. Clean Development
   • Don't pollute system Python
   • Easy to delete and recreate
   • Test with different Python versions

4. Permission Safety
   • No need for sudo/admin
   • Install packages in user space
""")


def demo_venv_structure():
    """Show the structure of a virtual environment."""
    
    print("\n" + "=" * 60)
    print("VIRTUAL ENVIRONMENT STRUCTURE")
    print("=" * 60)
    
    print("""
my_project/
├── venv/                          # Virtual environment directory
│   ├── bin/                       # (Scripts/ on Windows)
│   │   ├── python                 # Python interpreter (symlink)
│   │   ├── python3                # Another symlink
│   │   ├── pip                    # Package installer
│   │   ├── activate               # Activation script (bash)
│   │   ├── activate.csh           # Activation script (csh)
│   │   ├── activate.fish          # Activation script (fish)
│   │   └── Activate.ps1           # Activation script (PowerShell)
│   │
│   ├── include/                   # C headers for compilation
│   │
│   ├── lib/
│   │   └── python3.x/
│   │       └── site-packages/     # Installed packages go here
│   │           ├── pip/
│   │           ├── setuptools/
│   │           └── <your packages>/
│   │
│   └── pyvenv.cfg                 # Configuration file
│
├── src/                           # Your project code
├── requirements.txt               # Dependencies list
└── README.md
""")


def demo_current_environment():
    """Show information about the current Python environment."""
    
    print("\n" + "=" * 60)
    print("CURRENT PYTHON ENVIRONMENT")
    print("=" * 60)
    
    print(f"Python executable: {sys.executable}")
    print(f"Python version: {sys.version}")
    print(f"Platform: {sys.platform}")
    
    # Check if we're in a virtual environment
    in_venv = sys.prefix != sys.base_prefix
    print(f"\nIn virtual environment: {in_venv}")
    print(f"  sys.prefix (current): {sys.prefix}")
    print(f"  sys.base_prefix (system): {sys.base_prefix}")
    
    # Show paths
    print(f"\nKey Paths:")
    print(f"  Site-packages: {sysconfig.get_path('purelib')}")
    print(f"  Scripts/bin: {sysconfig.get_path('scripts')}")
    
    # Show sys.path (import search path)
    print(f"\nImport Search Path (sys.path):")
    for i, path in enumerate(sys.path[:5]):
        print(f"  {i}: {path}")
    if len(sys.path) > 5:
        print(f"  ... and {len(sys.path) - 5} more")


def demo_how_venv_works():
    """Explain how virtual environments work internally."""
    
    print("\n" + "=" * 60)
    print("HOW VIRTUAL ENVIRONMENTS WORK")
    print("=" * 60)
    
    print("""
MECHANISM:
──────────
1. CREATION (python -m venv myenv)
   • Creates directory structure
   • Copies or symlinks Python interpreter
   • Creates pyvenv.cfg with configuration
   • Installs pip and setuptools

2. ACTIVATION (source myenv/bin/activate)
   • Modifies PATH to prioritize venv's bin/
   • Sets VIRTUAL_ENV environment variable
   • Modifies shell prompt (optional)
   • That's it! No magic, just PATH manipulation

3. DEACTIVATION (deactivate)
   • Restores original PATH
   • Unsets VIRTUAL_ENV
   • Restores original prompt

KEY INSIGHT:
────────────
Activation is OPTIONAL! You can use venv without activating:
    
    # Instead of activating, just use full path:
    ./myenv/bin/python script.py
    ./myenv/bin/pip install package
    
    # Or set PATH manually:
    PATH=./myenv/bin:$PATH python script.py

pyvenv.cfg CONTENTS:
────────────────────
    home = /usr/bin                    # System Python location
    include-system-site-packages = false
    version = 3.11.0
""")


def demo_venv_commands():
    """Show common virtual environment commands."""
    
    print("\n" + "=" * 60)
    print("VIRTUAL ENVIRONMENT COMMANDS")
    print("=" * 60)
    
    print("""
CREATING VIRTUAL ENVIRONMENTS:
──────────────────────────────
# Standard venv (recommended)
python -m venv myenv

# With specific Python version
python3.11 -m venv myenv

# Include system packages
python -m venv --system-site-packages myenv

# Without pip (faster, smaller)
python -m venv --without-pip myenv


ACTIVATING:
───────────
# Linux/macOS (bash/zsh)
source myenv/bin/activate

# Windows (cmd)
myenv\\Scripts\\activate.bat

# Windows (PowerShell)
myenv\\Scripts\\Activate.ps1

# Fish shell
source myenv/bin/activate.fish


DEACTIVATING:
─────────────
deactivate


MANAGING PACKAGES:
──────────────────
# Install packages
pip install package_name

# Install from requirements
pip install -r requirements.txt

# Export current packages
pip freeze > requirements.txt

# List installed packages
pip list


OTHER VENV TOOLS:
─────────────────
• virtualenv - older, more features
• conda - for data science, manages Python itself
• pipenv - combines pip + virtualenv
• poetry - modern dependency management
""")


def demo_venv_vs_others():
    """Compare venv with other virtual environment tools."""
    
    print("\n" + "=" * 60)
    print("VENV vs OTHER TOOLS")
    print("=" * 60)
    
    print("""
┌─────────────┬────────────────────────────────────────────────┐
│ Tool        │ Description                                    │
├─────────────┼────────────────────────────────────────────────┤
│ venv        │ Built-in (Python 3.3+), lightweight, standard  │
│             │ Best for: Most Python projects                 │
├─────────────┼────────────────────────────────────────────────┤
│ virtualenv  │ Older, faster, more features                   │
│             │ Best for: Legacy projects, Python 2            │
├─────────────┼────────────────────────────────────────────────┤
│ conda       │ Full environment manager, manages Python too   │
│             │ Best for: Data science, non-Python deps        │
├─────────────┼────────────────────────────────────────────────┤
│ pipenv      │ Combines pip + venv, uses Pipfile              │
│             │ Best for: Application development              │
├─────────────┼────────────────────────────────────────────────┤
│ poetry      │ Modern, handles packaging too                  │
│             │ Best for: Library development, publishing      │
└─────────────┴────────────────────────────────────────────────┘
""")


def demo_venv_facts():
    """Key facts about virtual environments."""
    
    print("\n" + "=" * 60)
    print("KEY FACTS TO REMEMBER")
    print("=" * 60)
    
    print("""
📌 FACTS ABOUT VIRTUAL ENVIRONMENTS:

1. ISOLATION
   • Each venv has its own site-packages
   • sys.prefix points to venv directory
   • sys.prefix != sys.base_prefix when in venv

2. ACTIVATION
   • Just modifies PATH and VIRTUAL_ENV
   • Not strictly necessary - can use full paths
   • deactivate restores original environment

3. DETECTION
   • Check: sys.prefix != sys.base_prefix
   • Or: os.environ.get('VIRTUAL_ENV')

4. BEST PRACTICES
   • One venv per project
   • Always use requirements.txt
   • Don't commit venv/ to version control
   • Name it "venv" or ".venv" (conventional)

5. COMMON ISSUES
   • Wrong Python version: specify when creating
   • Permission errors: use venv, not system Python
   • Can't activate: check shell and path

6. INTERNALS
   • Python finds site-packages via sys.path
   • pyvenv.cfg controls environment behavior
   • Scripts use shebang to find correct Python
""")


if __name__ == "__main__":
    demo_what_is_venv()
    demo_venv_structure()
    demo_current_environment()
    demo_how_venv_works()
    demo_venv_commands()
    demo_venv_vs_others()
    demo_venv_facts()
