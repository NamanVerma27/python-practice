# -----------------------------------
# Dictionary declaration and initialization
tea_types = {"green tea": "Mild", "black tea": "Strong", "white tea": "Delicate"}
print("Initial dictionary of tea types:", tea_types)
# -----------------------------------

# -----------------------------------
# Accessing dictionary elements
green_tea_strength = tea_types["green tea"]        # Accessing value for key "green tea" ; if key doesn't exist, raises KeyError
black_tea_strength = tea_types.get("black tea")    # Accessing value for key "black tea" using get() ; returns None if key doesn't exist
# -----------------------------------

# -----------------------------------
# Changing dictionary elements
tea_types["oolong tea"] = "Medium"          # Adding a new key-value pair
tea_types["black tea"] = "Very Strong"      # Changing value for existing key "black tea"
# -----------------------------------

# -----------------------------------
# Traversing the dictionary
for tea in tea_types:
    print(f"{tea} : {tea_types[tea]}")  # Accessing value using key

for key , value in tea_types.items():   # Using items() to get key-value pairs
    print(f"{key} : {value}")

# Checking availability of a key
if "white tea" in tea_types:
    print("White tea is available in the dictionary.")
# -----------------------------------

# -----------------------------------
# Dictionary methods demonstration
tea_types = {"green tea": "Mild", "black tea": "Strong", "white tea": "Delicate"}
tea_types.update({"herbal tea": "Varies"})          # adding a new key-value pair at the end
removed_tea = tea_types.pop("black tea")            # removing a key-value pair and returns the value
all_keys = tea_types.keys()                         # getting all keys
all_values = tea_types.values()                     # getting all values
all_items = tea_types.items()                       # getting all key-value pairs
cleared_dict = tea_types.clear()                    # clearing the dictionary
# -----------------------------------

# -----------------------------------
# Referencing the dictionary to another variable
more_tea_types = tea_types
tea_types["chai tea"] = "Spiced"  # modifying the original dictionary

# change will be reflected in more_tea_types as well because both reference the same dictionary
print("Original dictionary after modification:", tea_types)
print("Referenced dictionary reflects the change:", more_tea_types)

# -----------------------------------
# Copying the dictionary to avoid reference issues
tea_types = {"green tea": "Mild", "white tea": "Delicate"}
more_tea_types = tea_types.copy()  # creating a shallow copy
tea_types["black tea"] = "Strong"  # modifying the original dictionary

print("Original dictionary after modification:", tea_types)
print("Copied dictionary remains unchanged:", more_tea_types)
# -----------------------------------

# -----------------------------------
# Dictionary comprehension
squared_num = {x: x**2 for x in range(1, 6)}  # Creating a dictionary of numbers and their squares
print("Dictionary of squared numbers:", squared_num)

even_squared_num = {x: x**2 for x in range(1, 11) if x % 2 == 0}  # Only even numbers
print("Dictionary of squared even numbers:", even_squared_num)
# -----------------------------------

# -----------------------------------
# Dictionary inside dictionary
tea_collections = {
    "Asian Teas": {
        "green tea": "Mild",
        "chai tea": "Spiced"
    },
    "European Teas": {
        "black tea": "Strong",
        "herbal tea": "Varies"
    }
}
print("Tea Collections:", tea_collections)

# Accessing nested dictionary elements
asian_green_tea_strength = tea_collections["Asian Teas"]["green tea"]
print("Strength of Asian Green Tea:", asian_green_tea_strength)
# -----------------------------------

# -----------------------------------
keys = ["green tea", "black tea", "white tea"]
values = ["Mild", "Strong", "Delicate"]

# Creating a dictionary using zip()
tea_dict = dict(zip(keys, values))
# -----------------------------------

# -----------------------------------
# Creating a dictionary with default value
new_dict = dict.fromkeys(keys , "Unknown")
# -----------------------------------

# -----------------------------------
# Merging two dictionaries
dict1 = {"green tea": "Mild", "black tea": "Strong"}
dict2 = {"white tea": "Delicate", "herbal tea": "Varies"}

merged_dict = {**dict1, **dict2}  # Merging using unpacking operator
# -----------------------------------