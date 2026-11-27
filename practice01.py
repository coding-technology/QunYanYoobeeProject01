
# Define the string
s = "hello world"

# Capitalize the first character of the string
print(s.capitalize())

#  Search for "world" from index 0 to 5, return -1 if not found
print(s.find("world", 0, 5))

# Convert all characters to lowercase
print(s.lower())

# Convert all characters to uppercase
print(s.upper())

#  Check if the substring starting at index 6 begins with "world"
print(s.startswith("world", 6))

# Split the string by space
print(s.split(" "))

# Format string with named placeholders
s2 = "Hello {name}, you are {age} years old."
print(s2.format(name="Alice", age=30))
