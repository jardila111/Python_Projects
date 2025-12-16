# total = 0
# for number in range(1, 101):
#     total += number
# print(total)

# print(sum(range(1, 101)))

for number in range(1, 101):
    reminder = number % 3
    if reminder == 0:
        print("Fizz")
    else:
        print(number)