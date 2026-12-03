# question # 8: what is the diff between deep and shallow copy in python?

# Shallow Copy:
# Duplicates only the top-level object; inner (nested)
# elements still point to the same objects in memory as the original.
import copy


obj = [1, 2, [3, 4]]
obj1 = copy.copy(obj) # or obj1 = list(obj)
obj1[1] = 99  # Modifying the copied object
obj1[2][0] = 100  # Modifying the nested list in the copied object

print("Shallow Copy:")
print("Original Object:", obj)  # Output: [1, 2, [3, 4]]
print("Copied Object:", obj1)    # Output: [1, 99, [100, 4]]


# Deep Copy:
# deep copy creates a new outer container and recursively copies every nested object inside it.

obj2 = copy.deepcopy(obj)
obj2[1] = 99  # Modifying the copied object
obj2[2][0] = 200  # Modifying the nested list in the copied object

print("Deep Copy:")
print("Original Object:", obj)  # Output: [1, 2, [100, 4]] coming from shallow copy
print("Copied Object:", obj2)    # Output: [1, 99, [200, 4]]

# A shallow copy creates a new outer object but keeps references to nested objects,
# so mutating a nested mutable item affects both copies.
# A deep copy creates a new outer object and recursively copies every nested object,
# making the copy completely independent of the original.

print("\n")


# question # 9: what are *args and **kwargs in python?

# *args allows a function to accept any number of positional arguments. 
# Collects extra positional arguments into a tuple.
def function_with_args(*args):
    for arg in args:
        print(arg)

# **kwargs allows a function to accept any number of keyword arguments.
# Collects extra keyword arguments into a dictionary.
def function_with_kwargs(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")

# Example usage:
function_with_args(1, 2, 3)
function_with_kwargs(name="Alice", age=30)

print("\n")

# question # 10: diff between return and yield?

# return: terminates the function and sends a value back to the caller.
# yield: pauses the function and sends a value back to the caller, but retains its state for the next call.

def function_with_return():
    return 5

def function_with_yield():
    yield 5
    yield 6

print("Function with return:")
result = function_with_return()
print(result)

print("\nFunction with yield:")
result = function_with_yield()
print(next(result))
print(next(result))

print("\n")