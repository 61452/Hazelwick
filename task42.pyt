import random
num=random.randint(1,100)

for i in range (1, 11):
    guess =int(input("enter a first guess: "))
while True:
    if guess > num:
        print("Higher")

    while True:
        if guess < num:
            print("lower")

