import random


lowest_number = 1
highest_number = 100
answer = random.randint(lowest_number, highest_number)
guesses = 0
is_running = True

print("Python Number Guessing Game")
print(f"Select a number between {lowest_number} and {highest_number}")

while is_running:
    guess = input("Enter your guess: ")

    if not guess.isdigit():
        print(f"Please enter a valid number between {lowest_number} and {highest_number}.")
        continue

    guess = int(guess)

    if guess < lowest_number or guess > highest_number:
        print(f"Please enter a number between {lowest_number} and {highest_number}.")
        continue

    guesses += 1

    if guess < answer:
        print("Too low!")
    elif guess > answer:
        print("Too high!")
    else:
        print(f"Correct! You guessed the number in {guesses} guesses.")
        is_running = False
