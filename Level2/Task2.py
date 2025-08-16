import random

def generate_range():
    start = random.randint(1, 30)
    end = random.randint(start + 5, start + 15)
    return start, end

def game():
    start, end = generate_range()
    number_to_guess = random.randint(start, end)
    guess = None

    print(f"\nI'm thinking of a number between {start} and {end}.")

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
    print("Welcome to the Random Range Number Guessing Game!")
    while True:
        game()
        play_again = input("\nDo you wish to play again? (yes/no): ").strip().lower()
        if play_again not in ["yes", "y"]:
            print("Thanks for playing! Goodbye.")
            break

main()