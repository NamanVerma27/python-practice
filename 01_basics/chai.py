from hello_world import chai , add

print("Chai is : " ,chai(5))

result = add(3, 4)
print("The sum is:", result)

# -------------------- EXECUTION PIPELINE STEPS --------------------
# Python Script (.py) -> Bytecode (.pyc) -> Python Virtual Machine (PVM) -> CPU Execution -> Output
# ------------------------------------------------------------------

# .pyc: Compiled bytecode files generated automatically when Python imports a module
# __pycache__: directory where Python stores compiled bytecode(.pyc) files
# Cach Invalidation: Python checks the modification time (mtime) and file size (or a SIP hash) stored in the .pyc header against the source .py file
#                    by python's internal compiler. If they don't match, the cache is invalidated.
# Python recompiles the Entire file's bytecode if cache is invalidated
# Python Versioning: Included in filenames (e.g., name.cpython-312.pyc = Python 3.12) 
#                    to avoid cross-version bytecode compatibility issues.
# ------------------------------

# works only for imported modules
# individual files can be directly executed without bytecode files(.pvc) generation
# eg: python hello_world.py will work without generating bytecode files
# ------------------------------

# Bytecode is not machine code
# Bytecode is a low-level set of instructions that is executed by the Python virtual machine (interpreter)
# Machine code is the set of instructions that is directly executed by the computer's CPU
# ------------------------------

# cpython definition:
# CPython is the default and most widely used implementation of the Python programming language
# python language is written in C and serves as the reference implementation for Python
# CPython compiles Python source code into bytecode, which is then interpreted by the CPython virtual machine
# ------------------------------
