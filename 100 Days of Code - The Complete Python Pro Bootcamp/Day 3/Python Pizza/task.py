print("Welcome to Python Pizza Deliveries!")
size = input("What size pizza do you want? S, M or L: ")
pepperoni = input("Do you want pepperoni? (Y/N): ")
extra_cheese = input("Do you want extra cheese? Y or N: ")

# todo: work out how much they have to pay based on their size choice
bill = 0
if size == "S":
    bill += 15
elif size == "M":
    bill += 20
elif size == "L":
    bill += 25
else:
    print("You enter an invalid input")

# todo: Work out how much to add to their bill based on their pepperoni choice

if pepperoni == "Y":
    if size == "S":
        bill += 2
    else:
        bill += 3

# todo: Work out how the amount whether thet want extra cheese or not

if extra_cheese == "Y":
    bill += 1

print(f"the price of a your pizza is: {bill}.")




