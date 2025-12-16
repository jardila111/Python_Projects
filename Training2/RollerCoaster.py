print("Welcome to Roller Coaster Calculator")

height = input("Enter the height of the roller coaster in cm: ")
height = int(height)
age = input("Enter your age: ")
age = int(age)
photo = input("Do you want a photo taken? Y or N: ")
bill = 0

if height >= 120:
    print("You can ride the roller coaster!")
else:
    print("Sorry, you have to grow taller before you can ride.")

if age <= 12:
    bill += 5
elif age > 12 and age <= 18:
    bill += 7
elif age >= 45 and age <= 55:
    bill += 0
else:
    bill = 12
    if photo == "Y":
        bill += 3
        print(f"Your final bill is ${bill}.")

