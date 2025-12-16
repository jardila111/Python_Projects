import random


stages = [
    '''
  +---+
  |   |
  O   |
 /|\\  |
 / \\  |
      |
=========''', # 0 Lives left (Game Over)
    '''
  +---+
  |   |
  O   |
 /|\\  |
 /    |
      |
=========''', # 1 Life left
    '''
  +---+
  |   |
  O   |
 /|\\  |
      |
      |
=========''', # 2 Lives left
    '''
  +---+
  |   |
  O   |
 /|   |
      |
      |
=========''', # 3 Lives left
    '''
  +---+
  |   |
  O   |
  |   |
      |
      |
=========''', # 4 Lives left
    '''
  +---+
  |   |
  O   |
      |
      |
      |
=========''', # 5 Lives left
    '''
  +---+
  |   |
      |
      |
      |
      |
========='''  # 6 Lives left (Start)
]

list_of_words = ["aardvark", "baboon", "camel"]
secret_word = random.choice(list_of_words)
lives = 6

display = ["_"] * len(secret_word)
guessed_letters = []

print(f"Let's play Hangman! You have {lives} lives.")
print(" ".join(display))

game_over = False

while not game_over:
    guess = input("Guess a letter: ").lower()

    if guess in guessed_letters:
        print(f"You've already guessed {guess}")
        continue

    guessed_letters.append(guess)


    if guess in secret_word:
        for i, letter in enumerate(secret_word):
            if letter == guess:
                display[i] = guess
    else:
        lives -= 1

    print(" ".join(display))
    print(stages[lives])

    if "_" not in display:
        game_over = True
        print("You win!")
    elif lives == 0:
        game_over = True
        print(f"You lose. The word was: {secret_word}")
