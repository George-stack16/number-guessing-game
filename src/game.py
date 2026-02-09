"""
Number Guessing Game
A simple game where the player tries to guess a random number between 1 and 100.
"""

import random


def get_random_number():
    """Generate a random number between 1 and 100."""
    return random.randint(1, 100)


def get_valid_input():
    """
    Get a valid integer input from the user.
    
    Returns:
        int: The user's guess as an integer
    """
    while True:
        try:
            user_input = int(input("Enter your guess (1-100): "))
            if 1 <= user_input <= 100:
                return user_input
            else:
                print("Please enter a number between 1 and 100.")
        except ValueError:
            print("Invalid input! Please enter a valid number.")


def play_game():
    """Main game loop."""
    print("=" * 50)
    print("Welcome to the Number Guessing Game!")
    print("=" * 50)
    print("\nI'm thinking of a number between 1 and 100.")
    print("Try to guess it in as few attempts as possible!\n")
    
    secret_number = get_random_number()
    attempts = 0
    guessed = False
    
    while not guessed:
        guess = get_valid_input()
        attempts += 1
        
        if guess == secret_number:
            guessed = True
            print(f"\n🎉 Congratulations! You guessed the number {secret_number}!")
            print(f"It took you {attempts} attempt(s).\n")
        elif guess < secret_number:
            print(f"📈 Your guess is too low. Try again!\n")
        else:
            print(f"📉 Your guess is too high. Try again!\n")
    
    return attempts


def main():
    """Run the game and ask if the player wants to play again."""
    play_again = True
    scores = []
    
    while play_again:
        attempts = play_game()
        scores.append(attempts)
        
        while True:
            response = input("Do you want to play again? (yes/no): ").lower().strip()
            if response in ['yes', 'y', 'no', 'n']:
                play_again = response in ['yes', 'y']
                break
            else:
                print("Please enter 'yes' or 'no'.")
    
    # Show game statistics
    print("\n" + "=" * 50)
    print("Game Statistics:")
    print("=" * 50)
    print(f"Total games played: {len(scores)}")
    print(f"Best score: {min(scores)} attempt(s)")
    print(f"Average attempts: {sum(scores) / len(scores):.1f}")
    print("Thanks for playing! Goodbye!\n")


if __name__ == "__main__":
    main()
