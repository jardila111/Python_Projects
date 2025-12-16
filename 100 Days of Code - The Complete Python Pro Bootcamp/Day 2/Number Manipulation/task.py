# bmi = 84 / 1.65 ** 2
a = 0

for _ in range(10):
    a += 1
    b = round(a * (1 + 0.09), 2)
    print(b)
