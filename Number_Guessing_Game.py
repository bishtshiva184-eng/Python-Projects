import random

num = random.randint(1, 10)

guess = int(input("Guess a number between 1 and 10: "))

if guess == num:
    print("Correct guess!")
else:
    print("Wrong guess")
    print("The number was:", num)
