# Declaration
student = {
    "name": "Alice",
    "age": 21,
    "major": "Computer Science"
}

# Accessing a value using its key
print(student["name"])  # Output: Alice

# Adding or Updating
student["grade"] = "A"   # Adds a new key
student["age"] = 22      # Updates existing key

# Removing a pair
del student["major"]

print(student)
# Output: {'name': 'Alice', 'age': 22, 'grade': 'A'}