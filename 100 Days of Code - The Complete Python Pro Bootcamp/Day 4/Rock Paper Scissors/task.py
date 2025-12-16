import random



rock = '''
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
'''

paper = '''
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
'''

scissors = '''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
'''
options = [rock, paper, scissors]

user_selection = input("\nPlease enter your selection: rock (R), paper (P) or scissors (S): ")
user_selection_str = str(user_selection)
user_selection_normalized = user_selection_str.lower()


# 1. Computer selects its move by index (0=rock, 1=paper, 2=scissors)
computer_index = random.randint(0, 2)
computer_move = options[computer_index]

print("Contender: ", computer_move)

if user_selection_normalized == "r":
    print(rock)
elif user_selection_normalized == "p":
    print(paper)
else:
    print(scissors)

# 2. Get the user's move index (0, 1, or 2)
# We need to convert the user's letter input back into an index for easy comparison.

user_index = -1 # Initialize to an invalid value

if user_selection_normalized == "r":
    user_index = 0
elif user_selection_normalized == "p":
    user_index = 1
elif user_selection_normalized == "s":
    user_index = 2
else:
    print("Invalid input. Please run again and select R, P, or S.")
    # You should exit or handle the error here, but for now we'll continue.

# 3. Game Logic (A general formula for Rock-Paper-Scissors index comparison)
# The indices are: 0 (Rock), 1 (Paper), 2 (Scissors)
# You win if:
#   - user=0 (R) and computer=2 (S) -> (0-2) % 3 == 1
#   - user=1 (P) and computer=0 (R) -> (1-0) % 3 == 1
#   - user=2 (S) and computer=1 (P) -> (2-1) % 3 == 1

if user_index == computer_index:
    print("It's a draw!!")
elif (user_index - computer_index) % 3 == 1:
    print("You win!!")
elif user_index != -1: # Only check this if the user input was valid
    print("You lose!!")