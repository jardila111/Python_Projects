import random

letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']
numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']

print("Welcome to the PyPassword Generator!")
nr_letters = int(input("How many letters would you like in your password?\n"))
nr_symbols = int(input(f"How many symbols would you like?\n"))
nr_numbers = int(input(f"How many numbers would you like?\n"))

len_password = nr_letters + nr_symbols + nr_numbers

pass_letters_list = []

for index_letters in range(nr_letters):
    pass_letters = letters[random.randint(0, len(letters)-1)]
    pass_letters_list.append(pass_letters)
    #print(pass_letters, end='')

pass_symbols_list = []

for index_symbol in range(nr_symbols):

    pass_symbols = symbols[random.randint(0, len(symbols)-1)]
    pass_symbols_list.append(pass_symbols)
    #print(pass_symbols, end='')

pass_numbers_list = []

for index_numbers in range(nr_numbers):
    pass_numbers = numbers[random.randint(0, len(numbers)-1)]
    pass_numbers_list.append(pass_numbers)
    #print(pass_numbers, end='')

pass_letters_list.extend(pass_symbols_list)
pass_letters_list.extend(pass_numbers_list)

random.shuffle(pass_letters_list)

random_password ="".join(pass_letters_list)
print(random_password)















