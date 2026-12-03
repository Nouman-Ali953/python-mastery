print("Hello world this is the basics of python")

# question # 1: what is python?
###  Python is an interpreted, object oriented, high level programming language with dynamic semantics.

#dynamic semantics means that the meaning and behavior of code are determined at runtime (while the program is running) rather than fixed before execution.
 
# Interpreted means that a program's code is translated and executed line by line at runtime, rather than being translated all at once into machine code before the program ever starts. 



# question # 2: is python is compiled or interpreted language?
# How Python Runs Your Code (The 2-Step Process)

# When you run a Python file (.py), Python quietly performs two steps automatically:
# 1. Compilation (to Bytecode): First, Python compiles your human-readable source code
# into a lower-level, simplified format called bytecode (.pyc files).
# This isn't full machine code for your computer's processor yet,
# just an intermediate step that is faster for Python to read.

# 2. Interpretation (by the PVM): Next, the Python Virtual Machine (PVM)—which is the
# actual interpreter—reads that bytecode line by line and translates it
# into machine code for your computer to execute.


# question # 3: Built-in Data Types in Python
# Python has the following built-in data types:
# 1. Numeric Types: int, float, complex
# 2. Sequence Types: list, tuple, range 

# range is an immutable, lazy sequence of integers in Python that generates values on the fly
# instead of storing them in memory like a list


# In Python, the range data type represents an immutable sequence of numbers,
# most commonly used to loop a specific number of times in for loops.
# Instead of storing all the numbers in memory at once,
# it saves space by generating each number on the fly as you need it


# 3. Text Type: str
# 4. Mapping Type: dict
# 5. Set Types: set, frozenset
# 6. Boolean Type: bool
# 7. None Type: NoneType
# 8. Binary Types: bytes, bytearray, memoryview

# 8. Binary Types: Store and manipulate raw binary (byte) data.
# x = b"Hello"            # bytes: An immutable sequence of raw bytes (integers 0–255).
# x = bytearray(5)        # bytearray: A changeable (mutable) sequence of raw bytes.
# x = memoryview(bytes(5))# memoryview: Exposes the internal memory buffer of a binary object without copying it.
# x=b"Hello"            # bytes: An immutable sequence of raw bytes (integers 0–255).
# print(bytes(5))            # bytes: An immutable sequence of raw bytes (integers 0–255).
# print(bytearray(5))        # bytearray: A changeable (mutable) sequence of raw bytes.
# print(memoryview(x))# memoryview: Exposes the internal memory buffer of a binary object without copying it.


# question # 5: diff betw is and ==?

# In Python, == is the equality operator, which checks whether the values of two objects are the same. On the other hand, is is the identity operator,
# which checks whether two variables point to the exact same memory address.


# question # 6: what is diff between the shallow and deep copy in python?


