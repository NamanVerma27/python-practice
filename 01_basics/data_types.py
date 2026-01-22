# Objects: Data Types in Python

# Integer
age = 25

# Float
height = 5.9

# String
name = "Alice"

# Boolean
is_student = True

# List
fruits = ["apple", "banana", "cherry"]
mixed_list = [1, "hello", 3.14, True]
nested_list = [1, [2, 3], [4, [5, 6]]]
nested_mixed_list = [1, ["text", 2.5], [True, [3, "more text"]]]

# Tuple
coordinates = (10.0, 20.0)
mixed_tuple = (1, "world", 2.71, False)
nested_tuple = (1, (2, 3), (4, (5, 6)))
nested_mixed_tuple = (1, ("text", 2.5), (True, (3, "more text")))

# Dictionary
person = {"name": "Bob", "age": 30, "city": "New York"}
more_info = {"hobbies": ["reading", "traveling"], "is_employed": False}

# Set
unique_numbers = {1, 2, 3, 4, 5}

# Displaying the data types
print("type of age:", type(age))

# ------------------------------
# Mutable vs Immutable Data Types
# Mutable data types can be changed after their creation, while immutable data types cannot be changed.
# ------------------------------
# Mutable: List, Dictionary, Set
# Immutable: Integer, Float, String, Tuple, Boolean
# ------------------------------