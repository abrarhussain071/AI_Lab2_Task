# Declaration (Note the curly braces)
user_ids = {101, 102, 103, 101, 105}

# Sets automatically discard duplicates
print("Set after auto-deduplication:", user_ids) 
# Output: {101, 102, 103, 105}

# Adding and Removing
user_ids.add(106)
user_ids.remove(102)

# Set Math (Very powerful in Python)
admins = {101, 103}
print("Is 101 an admin?", 101 in admins) # Fast lookup: True