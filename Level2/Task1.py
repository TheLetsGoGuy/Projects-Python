import random

def game():
    number_to_guess = random.randint(1, 100)
    guess = None

    print("\nI'm thinking of a number between 1 and 100.")

    while guess != number_to_guess:
        try:
            guess = int(input("Take a guess: "))
            if guess < number_to_guess:
                print("Too low! Try again.")
            elif guess > number_to_guess:
                print("Too high! Try again.")
            else:
                print("Congratulations! You guessed it right.")
        except ValueError:
            print("Please enter a valid number.")

def main():
    print("Welcome to the Number Guessing Game!")
    while True:
        game()
        play_again = input("\nDo you wish to play again? (yes/y,no/n): ").strip().lower()
        if play_again not in ["yes", "y"]:
            print("Thanks for playing! Goodbye.")
            break

main()