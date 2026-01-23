# --------------------------------------------
# declaration of string variables
greeting = "Hello, World!"

# multi-line string
description = """This is a multi-line string
It can span multiple lines with the same format"""

# string with special characters
special_string = "He said, \"It's a beautiful day!\" \nLet's enjoy it."

# printing strings
print("Normal String: ", greeting)
print("Multi-line String: ", description)
print("Special Characters String: ", special_string)
# --------------------------------------------
print("--------------------------------------------")
# --------------------------------------------
# Slicing strings
sample_string = "PythonProgramming" 

entire_string = sample_string[:]   # entire string
first_five = sample_string[:6]     # 'Python'
last_five = sample_string[-6:]     # 'ming'
middle_part = sample_string[6:13]  # 'Program'
hopping_slice = sample_string[::2]  # every second character

# displaying sliced parts
print("Entire string: ", entire_string)
print("First five characters: ", first_five)
print("Last five characters: ", last_five)
print("Middle part: ", middle_part)
print("Hopping slice (every second character): ", hopping_slice)
# --------------------------------------------
print("--------------------------------------------")
# --------------------------------------------
# String methods demonstration
test_string = "  Hello, Python String Methods!  "

stripped_string = test_string.strip()                   # removes leading and trailing spaces
upper_case = test_string.upper()                        # converts to uppercase
lower_case = test_string.lower()                        # converts to lowercase
replaced_string = test_string.replace("Python", "Java") # replaces substring
split_string = test_string.split()                      # splits string by spaces , returns list ; [split(",") , split("-") for comma , hyphen etc ]
find_index = test_string.find("Python")                 # finds substring, returns index ; -1 if not found
count_o = test_string.count("o")                        # counts occurrences of substring

# displaying results of string methods
print("Original string: ", test_string)
print("String with leading/trailing spaces removed: ", stripped_string)
print("String in uppercase: ", upper_case)
print("String in lowercase: ", lower_case)
print("String with replaced substring: ", replaced_string)
print("String split by space: ", split_string)
print("Index of 'Python' in string: ", find_index)
print("Original string remains unchanged: ", test_string)
print("Count of 'o' in string: ", count_o)
# --------------------------------------------
print("--------------------------------------------")
# --------------------------------------------