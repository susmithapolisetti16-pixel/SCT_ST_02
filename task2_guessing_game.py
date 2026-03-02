import random

print("Welcome to Number Guessing Game!")

# Generate random number between 1 and 100
number = random.randint(1, 100)

guess = int(input("Guess a number between 1 and 100: "))

if guess == number:
    print("🎉 Congratulations! You guessed correctly!")

elif guess > number:
    print("Too High! The correct number was", number)

else:
    print("Too Low! The correct number was", number)