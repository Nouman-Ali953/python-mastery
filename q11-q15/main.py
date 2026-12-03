# question # 11: list comprehension in python?

# List comprehension is a concise way to create lists in Python.
# It allows you to generate a new list by applying an expression to each item in an existing iterable.

# Basic syntax:
# [expression for item in iterable]

# Example:
squares = [x**2 for x in range(10)]
print(squares)  # Output: [0, 1, 4, 9, 16, 25, 36, 49, 64, 81]

# With a condition:
even_squares = [x**2 for x in range(10) if x % 2 == 0]
print(even_squares)  # Output: [0, 4, 16, 36, 64]

print("\n")

# question # 12: diff btw break, continue, and pass in python?

# break: terminates the loop and exits the loop body.
# continue: skips the current iteration and moves to the next iteration.
# pass: does nothing and is used as a placeholder when a statement is required syntactically but no action is needed.

for i in range(5):
    if i == 2:
        break
    print(i)  # Output: 0, 1
print("\n")

for i in range(5):
    if i == 2:
        continue
    print(i)  # Output: 0, 1, 3, 4
print("\n")

for i in range(5):
    if i == 2:
        pass
    else:
        print(i)  # Output: 0, 1, 3, 4
print("\n")

# question # 13: diff btw local, global, and nonlocal variables in python?

# Local variables are defined within a function and are only accessible within that function.
# Global variables are defined outside any function and are accessible from anywhere in the program.
# Nonlocal variables are defined in an enclosing function and are accessible from a nested function.

def outer():
    msg = "hello"
    count = 0

    def inner():
        print(msg)       # Reading works directly — no 'nonlocal' needed
        nonlocal count   # Needed to rebind 'count' in outer()
        count += 1
        return count

    return inner()

inner_func = outer()
print(inner_func)  # Output: 1
print("\n")


# question # 14: exception handling in python?

# Exception handling in Python uses try, except, else,
# and finally to catch runtime errors gracefully instead of crashing the program.

try:
    x = 1 / 0
except ZeroDivisionError:
    print("Error: Division by zero is not allowed.")
finally:
    print("This will always be executed.")
print("\n")


# question # 15: what is the difference between append() and extend() in python?
print("The difference between append() and extend() in python:")
print("- append() adds single element to the end of a list.")
print("- extend() adds all elements of the iterable to the end of the list.")

a = [1, 2]
a.append([3, 4])
print(a)          # [1, 2, [3, 4]]  — nested list added as 1 element

b = [1, 2]
b.extend([3, 4])
print(b)          # [1, 2, 3, 4]    — elements 3 and 4 added individually

print("\n")

s = ["a"]
s.append("bc")
print(s)          # ['a', 'bc']

t = ["a"]
t.extend("bc")
print(t)          # ['a', 'b', 'c'] — strings are iterable

# "append() adds its argument as a single element at the end
# of a list—so passing a list creates a nested list—while 
# extend() iterates over an iterable and appends each item individually.
# Both modify the list in place and return None. "

