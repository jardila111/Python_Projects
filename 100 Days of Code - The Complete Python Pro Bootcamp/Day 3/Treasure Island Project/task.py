print(r'''
     ____...------------...____
               _.-"` /o/__ ____ __ __  __ \o\_`"-._
             .'     / /                    \ \     '.
             |=====/o/======================\o\=====|
             |____/_/________..____..________\_\____|
             /   _/ \_     <_o#\__/#o_>     _/ \_   \
             \_________\####/_________/
              |===\!/========================\!/===|
              |   |=|          .---.         |=|   |
              |===|o|=========/     \========|o|===|
              |   | |         \() ()/        | |   |
              |===|o|======{'-.) A (.-'}=====|o|===|
              | __/ \__     '-.\uuu/.-'    __/ \__ |
              |==== .'.'^'.'.====|
              |  _\o/   __  {.' __  '.} _   _\o/  _|
              `""""-""""""""""""""""""""""""""-""""`
''')
print("Welcome to Treasure Island.")
print("Your mission is to find the secret treasure.")

move_1 = input("Do you want to move to the right or to the left?: ").lower()
if move_1 == "left":
    print("Great job you avoid the hole")
    move_2 = input("Do you want to swim or wait: ").lower()
    if move_2 == "wait":
        print("Good job! You are safe!")
        move_3 = input("Wait!!, There are four doors, which one you choose 1, 2, 3 or 4?: ")
        move_3_int = int(move_3)
        if move_3 == "1":
            print("Bad luck. You were burnt to ashes by a blaze!!!")
        elif move_3 == "2":
            print("Giz. You were eaten by beasts!!!")
        elif move_3 == "3":
            print("Unfortunately you died suffocated in quick sands!!!")
        else:
            print("Congratulations. You found the secret treasure.")
    else:
        print("Attacked by carnivore trouts")
else:
    print("Sorry You fall into a hole, Game Over!")