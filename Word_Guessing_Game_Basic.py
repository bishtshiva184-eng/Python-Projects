import random

words = ["python", "apple", "school", "mobile", "cricket"]

word = random.choice(words)
attempts = 5

print("Welcome to Word Guessing Game!")
print("Guess the hidden word.")
print("You have 5 chances.")

while attempts > 0:
    guess = input("\nEnter your guess: ").lower()

    if guess == word:
        print("Correct! You guessed the word.")
        break
    else:
        attempts = attempts - 1
        print("Wrong guess!")

        if attempts > 0:
            print("Chances left:", attempts)
        else:
            print("Game over!")
            print("The correct word was:", word)
