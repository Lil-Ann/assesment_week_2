# ogin Attempts (while loop)
# Set the correct password
correct_password = "pass123"
# Initialize attempt counter
attempts = 0
# Maximum attempts
max_attempts = 3
while attempts < max_attempts:
    password = input("Enter your password: ")
    if password == correct_password:
        print("Access granted")
        break
    else:
        print("Wrong password, try again")
        attempts += 1
if attempts == max_attempts:
    print("Account locked.")