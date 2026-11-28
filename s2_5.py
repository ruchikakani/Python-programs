import random

# System selects a random number between 1 and 100
secret_number = random.randint(1, 100)

attempts = 7

print("=== Number Guessing Game ===")
print("I have selected a number between 1 and 100.")
print("You have 7 attempts to guess it.")

for i in range(1, attempts + 1):
    guess = int(input(f"\nAttempt {i}: Enter your guess: "))

    if guess == secret_number:
        print("🎉Whohoo! You guessed the correct number.")
        break
    elif guess < secret_number:
        print("Too Low! Try again.")
    else:
        print("Too High! Try again.")

else:
    print("\n You have used all 7 attempts.")
    print("The correct number was:", secret_number)