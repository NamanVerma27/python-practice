# Basic arithmetic operations in Python
x , y , z = 10, 3.2, 2
addition = x + y          # Addition
adn_int = int(addition)   # Convert to integer if needed
subtraction = x - y       # Subtraction
multiplication = x * y    # Multiplication
division = x / y          # Division (results in float)
floor_division = x // y   # Floor Division (results in integer)
modulus = x % y           # Modulus (remainder)
exponentiation = z ** y   # Exponentiation  # z raised to the power of y
# --------------------------------------------

# Displaying the results
print("Addition:", addition)
print("Addition as Integer:", adn_int)
print("Subtraction:", subtraction)
print("Multiplication:", multiplication)
print("Division:", division)
print("Floor Division:", floor_division)
print("Modulus:", modulus)
print("Exponentiation:", exponentiation)
# --------------------------------------------

# --------------------------------------------
# Operator overloading means that the same operator can have different meanings based on the context (data types involved).
# For example, the + operator can perform addition for numbers and concatenation for strings.
# Example of operator overloading with strings
str1 = "Hello, "
str2 = "World!"
concatenated_str = str1 + str2  # String concatenation using +
repeated_str = str1 * 3         # String repetition using *
print("Concatenated String:", concatenated_str)
print("Repeated String:", repeated_str)
# --------------------------------------------

# --------------------------------------------
# formatting numbers in strings
pi = 3.141592653589793
print("Pi rounded to 2 decimal places: {:.2f}".format(pi))
# --------------------------------------------

# --------------------------------------------
# Importing the math module for advanced mathematical operations
import math
floor_value = math.floor(3.7)  # Rounds down to the nearest integer
ceil_value = math.ceil(3.2)    # Rounds up to the nearest integer
truncated_value = math.trunc(3.9)  # Truncates the decimal part
square_root = math.sqrt(16)  # Square root

# Displaying the results from math module
print("Floor Value:", floor_value)
print("Ceil Value:", ceil_value)
print("Truncated Value:", truncated_value)
print("Square Root of 16:", square_root)
# --------------------------------------------

# --------------------------------------------
# Importing the random module for generating random numbers
import random
random_float = random.random()  # Generates a random float between 0.0 and 1.0
random_int = random.randint(1, 10)  # Generates a random integer between 1 and 10 (inclusive)
random_choice = random.choice(['apple', 'banana', 'cherry'])  # Randomly selects an item from the list
random_sample = random.sample(range(1, 100), 5)  # Randomly selects 5 unique numbers from 1 to 99

random_shuffle_list = ['spade', 'heart', 'diamond', 'club']
random_shuffle_result = random.shuffle(random_shuffle_list)  # Shuffles the list in place

# Displaying the results from random module
print("Random Float:", random_float)
print("Random Integer:", random_int)
print("Random Choice:", random_choice)
print("Random Sample:", random_sample)
print("Randomly Shuffled List:", random_shuffle_list)
# --------------------------------------------

# --------------------------------------------
float_issue = (0.1 + 0.1 + 0.1) - 0.3
print("Float Issue:", float_issue)  # Demonstrating floating-point precision issue

from decimal import Decimal, getcontext
decimal_fixed = (Decimal('0.1') + Decimal('0.1') + Decimal('0.1')) - Decimal('0.3')
print("Decimal Fixed:", decimal_fixed)  # Demonstrating floating-point precision issue with Decimal
# --------------------------------------------

