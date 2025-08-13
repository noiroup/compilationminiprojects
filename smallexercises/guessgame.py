import random

def guess_game():
    number = random.randint(1, 10)
    attempts = 3

    print("\nI'm thinking of a number between 1 and 10...")

    while attempts > 0:
        try:
            guess = int(input("Take a guess: "))
        except ValueError:
            print("Please enter a valid number.")
            continue

        if guess == number:
            print("🎉 Correct! You win!")
            return
        elif guess < number:
            print("Too low!")
        else:
            print("Too high!")

        attempts -= 1

    print(f"❌ Out of tries! The number was {number}.")

def play():
    while True:
        guess_game()
        again = input("\nDo you want to play again? (yes/no): ").lower()
        if again not in ["yes", "y"]:
            print("Thanks for playing! 👋")
            break

# Start the game
play()
