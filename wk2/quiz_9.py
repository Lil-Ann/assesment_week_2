## Favorite Fruits (Nested Loop Challenge)
colors = ["red", "green", "yellow"]
fruits = ["apple", "banana", "pear"]
# Counter for total combinations
count = 0
for color in colors:
    for fruit in fruits:
        print(f"{color} : {fruit}")
        count += 1
print(f"Total combinations printed: {count}")