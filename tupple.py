# Declaration (Note the parentheses)
office_location = (40.7128, -74.0060) # Latitude and Longitude

# Tuples allow duplicates, but you usually use them for unique records
colors_rgb = (255, 0, 0, 255)

# Attempting to change a tuple will CRASH the program:
# office_location[0] = 41.0  <-- TypeError: 'tuple' object does not support item assignment

print("Tuple:", office_location)
# Output: (40.7128, -74.006)