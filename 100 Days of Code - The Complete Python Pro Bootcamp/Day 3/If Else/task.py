print("Welcome to the rollercoaster!")
height = int(input("What is your height in cm? ")) # input, Asking the user their height?


bill = 0

if height > 120:
    print("You can ride the rollercoaster!")

    age = int(input("What is your age? ")) # input Asking the user their age?

    if age <= 12:
        bill += 5
        print(f"Children ticket price is ${bill}")

    elif age <= 18:
        bill += 7
        print(f"Youth ticket ${bill} Ticket")

    elif 45 <= age <= 55:
        bill += 0
        print(f"Senior ticket ${bill} Ticket")

    else:
        bill += 12
        print(f"Adult ticket ${bill} Ticket")

    wants_photo = input("Do you like a picture?: (Y/N) ")
    if wants_photo == "Y":
        # add $3 to the bill
        bill += 3
    else:
        bill += 0

    print(f"Your bill is: ${bill}")

else:
    print("Sorry you have to grow taller before you can ride the rollercoaster!")


