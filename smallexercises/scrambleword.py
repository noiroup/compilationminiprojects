import random

def scramble_word(word):
    letters = list(word)
    random.shuffle(letters)
    return ''.join(letters)

def get_word_by_difficulty(level):
    easy_words = ["cat", "dog", "sun", "hat", "ball"]
    medium_words = ["python", "banana", "planet", "guitar", "pencil"]
    hard_words = ["elephant", "keyboard", "triangle", "backpack", "calendar"]

    if level == "easy":
        return random.choice(easy_words)
    elif level == "medium":
        return random.choice(medium_words)
    else:
        return random.choice(hard_words)

def play_word_scramble():
    print("\nChoose difficulty: easy / medium / hard")
    level = input("Difficulty: ").lower()

    if level not in ["easy", "medium", "hard"]:
        print("Invalid choice. Defaulting to medium.")
        level = "medium"

    original = get_word_by_difficulty(level)
    scrambled = scramble_word(original)

    print("\n🔀 Unscramble this word:", scrambled)
    attempts = 3

    while attempts > 0:
        guess = input("Your guess: ").lower()
        if guess == original:
            print("🎉 Correct! You win!")
            return
        else:
            print("❌ Nope!")
            attempts -= 1

    print(f"💥 You're out of tries! The word was: {original}")

def play():
    while True:
        play_word_scramble()
        again = input("\nPlay again? (yes/no): ").lower()
        if again not in ["yes", "y"]:
            print("Thanks for playing! 👋")
            break

# Start the game
play()

