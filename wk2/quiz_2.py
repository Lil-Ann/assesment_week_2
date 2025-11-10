# Admission Fee Calculator
# enter user's name 
name = input("Enter your name: ")
# enter user's age
age = int(input("Enter your age: "))
# Determine admission fee
if age < 12:
    fee = 100
else:
    if age <= 18:
        fee = 200
    else:
        fee = 300

print(f"{name} pays {fee} KES for admission.")