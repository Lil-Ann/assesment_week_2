# Login Simulation
# Set variables
stored_email = "user@example.com"
stored_password = "12345"
# ask for email
email = input("Enter your email: ")
# ask for password
password = input("Enter your password: ")
if email == stored_email and password == stored_password:
    print("Login successful!")
else:
    print("Invalid credentials!")