import random

def number_guessing_game():
    print(" Welcome to the Number Guessing Game!")
    print("I'm thinking of a number between 1 and 100.")

    number = random.randint(1, 100)
    attempts = 0
    guess = 0

    while guess != number:
        try:
            guess = int(input("Enter your guess: "))
            attempts += 1
            if guess < number:
                print("Too low!  Try again.")
            elif guess > number:
                print("Too high!  Try again.")
            else:
                print(f" Congratulations! You guessed the number {number} in {attempts} attempts.")
        except ValueError:
            print(" Please enter a valid integer.")

if __name__ == "__main__":
    number_guessing_game()
