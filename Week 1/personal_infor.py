# Name: Vaibhavi BH
# Project: Personal Information Manager
# Description: Stores and displays personal information using variables,
# user input, validation, and formatted output.

# Welcome message
print("=" * 50)
print("      WELCOME TO PERSONAL INFORMATION MANAGER")
print("=" * 50)

# Static personal information
name = "Vaibhavi"
age = 20
city = "Bangalore"
hobby = "Sketching"

# Calculate age in months
age_in_months = age * 12

# Get favorite food with validation
favorite_food = input("Enter your favorite food: ").strip()
while favorite_food == "":
    print("Favorite food cannot be empty!")
    favorite_food = input("Enter your favorite food: ").strip()

# Get favorite color with validation
favorite_color = input("Enter your favorite color: ").strip()
while favorite_color == "":
    print("Favorite color cannot be empty!")
    favorite_color = input("Enter your favorite color: ").strip()

# Format inputs using string methods
favorite_food = favorite_food.title()
favorite_color = favorite_color.title()
city = city.title()
hobby = hobby.title()

# Display all information
print("\n" + "=" * 50)
print("          PERSONAL INFORMATION SUMMARY")
print("=" * 50)

print(f"Name           : {name}")
print(f"Age            : {age} years")
print(f"Age in Months  : {age_in_months} months")
print(f"City           : {city}")
print(f"Hobby          : {hobby}")
print("-" * 50)
print(f"Favorite Food  : {favorite_food}")
print(f"Favorite Color : {favorite_color}")

print("=" * 50)

# Goodbye message
print(f"\nThank you, {name}! Have a wonderful day!")
print("Goodbye!")