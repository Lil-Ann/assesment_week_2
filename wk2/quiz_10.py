# Membership Checker
car_types = ["jeep", "suv", "sedan"]
# enter a car name
car = input("Enter a car type: ")
# Check if the car is in the list
if car in car_types:
    print("We have that car type!")
else:
    print("Sorry, not available.")