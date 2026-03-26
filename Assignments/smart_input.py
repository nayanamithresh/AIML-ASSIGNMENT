
name = input("Enter name: ")
age = int(input("Enter age: "))
hobby = input("Enter hobby: ")

# Tuple for categories
categories = ("Child", "Teenager", "Adult", "Senior")

# Condition
if age < 13:
    category = categories[0]
elif age < 20:
    category = categories[1]
elif age < 60:
    category = categories[2]
else:
    category = categories[3]

# List to store data
user = [name, age, hobby]

# Output
print("\n Hello", user[0] + "!")
print("You are a", category, "and you like", user[2])