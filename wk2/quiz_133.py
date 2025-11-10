# Type Identifier

# input any value
user_input = input("Enter any value: ")

# Try converting to int or float
try:
    # ty integer
    value = int(user_input)
    data_type = "int"
except ValueError:
    try:
        # Then try float
        value = float(user_input)
        data_type = "float"
    except ValueError:
        # If both fail, treat as string
        value = user_input
        data_type = "str"
print(f"Raw input: {user_input}")
print(f"Identified data type: {data_type}")