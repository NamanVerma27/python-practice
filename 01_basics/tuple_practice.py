# --------------------------------
# Tuple declaration and Initialization
teas = ("green tea", "black tea", "white tea")
print("Initial tuple of teas:", teas)
# --------------------------------

# --------------------------------
# Accessing tuple elements
first_tea = teas[0]          # Accessing first element
second_tea = teas[1]         # Accessing second element
last_tea = teas[-1]          # Accessing last element
# --------------------------------

# --------------------------------
# Tuple unpacking
green, black, white = teas
print("Unpacked teas:", green, black, white)
# --------------------------------

# --------------------------------
# Tuple immutability demonstration
try:
    teas[0] = "oolong tea"  # Attempting to modify a tuple element
except TypeError as e:
    print("Error:", e)
# --------------------------------

# --------------------------------
# Traversing the tuple
for tea in teas:
    print("Tea type:", tea)

for index, tea in enumerate(teas):
    print(f"Tea at index {index} : {tea}")
# --------------------------------

# --------------------------------
# Tuple methods demonstration
teas = ("green tea", "black tea", "white tea", "green tea")

count_green = teas.count("green tea")  # Counting occurrences of "green tea"
index_black = teas.index("black tea")   # Finding index of "black tea"
# they are immutable, so no methods like append or remove
# --------------------------------