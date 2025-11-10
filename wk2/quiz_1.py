# age_access_if_else.py
age_input = input("Please enter your age: ")

try:
    age = int(age_input)
except ValueError:
    print("Invalid input! Please enter a valid whole number for age.")
    import sys
    sys.exit()
if age > 18:
    print("Access granted — you receive a complimentary drink!")
else:                    
    if age >= 16:         
        print("Access granted — enjoy a juice pack!")
    else:                 
        print("Access denied — you're too young!")