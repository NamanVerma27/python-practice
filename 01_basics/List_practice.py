# ------------------------------------
# List declaration and initialization
teas = ["Green Tea", "Black Tea", "Oolong Tea", "White Tea"]
print("Initial list of teas:", teas)
# ------------------------------------
print("------------------------------------")
# ------------------------------------
# Accessing list elements
first_tea = teas[0]          # First element
last_tea = teas[-1]          # Last element
sublist_teas = teas[1:3]     # Sublist from index 1 to 2
# --------------------------------

# --------------------------------
# changing list elements
teas[2] = "Herbal Tea"       # Changing "Oolong Tea"
teas[1:2] = ["Chai Tea"]     # Changing "Black Tea"
teas[1:3] = ["lemon Tea", "Mint Tea"]  # Changing "Chai Tea" and "Herbal Tea"
teas[1:2] = []              # Removing "lemon Tea"
# --------------------------------

# --------------------------------
teas = ["Green Tea", "Black Tea", "Oolong Tea", "White Tea"]

# traversing the list
for tea in teas:
    print(tea , end=" | ")     # end=" | " to keep output in one line

# checking availability of an item
if "Oolong Tea" in teas:
    print("\nOolong Tea is available in the list.")
# --------------------------------

# --------------------------------
# List methods demonstration
teas = ["Green Tea", "Black Tea", "Oolong Tea"]
teas.append("White Tea")               # adding an item at the end
teas.insert(1, "Chai Tea")             # inserting at index 1
teas.remove("Black Tea")               # removing an item
popped_tea = teas.pop()                # removing last item and returns it
teas.sort()                            # sorting the list
teas.reverse()                         # reversing the list
tea_count = teas.count("Green Tea")    # counting occurrences
index_of_oolong = teas.index("Oolong Tea")  # finding index of an item
# --------------------------------

# --------------------------------
# referencing the list to another variable
more_teas = teas
teas.append("Herbal Tea")  # modifying the original list

# change will be reflected in more_teas as well because both reference the same list
print("Original list after modification:", teas)
print("Referenced list reflects the change:", more_teas)
# --------------------------------
# copying the list to avoid reference issues
teas = ["Green Tea", "Chai Tea", "Oolong Tea"]
more_teas = teas.copy()  # creating a shallow copy
teas.append("White Tea")  # modifying the original list

# change will NOT be reflected in more_teas because it's a separate copy
print("Original list after modification:", teas)
print("Copied list remains unchanged:", more_teas)
# ------------------------------------

# ------------------------------------
# List comprehension
square_numbers = [x**2 for x in range(1, 11)] # syntax: [operation loop]

just_even_numbers = [x for x in range(1, 21) if x % 2 == 0] # syntax: [operation loop condition]
# ------------------------------------