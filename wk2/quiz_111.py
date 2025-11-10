# Dictionary Access Validation
user_profile = {
    "name": "Jane Doe",
    "email": "jane@example.com",
    "verified": False
}
# Ask the user for verification status
response = input("Has the user verified their account? (yes/no): ")
if response == "yes":
    user_profile["verified"] = True
    print("Updated profile:", user_profile)
else:
    print("Verification pending.")