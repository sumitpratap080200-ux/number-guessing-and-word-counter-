"""
Project 02: Number Guessing Game & Word Counter

"""

import random
import string
from collections import Counter


# -------------------- NUMBER GUESSING GAME --------------------

def play_game():
    """Play a number guessing game and return the player's score."""
    best_score = play_game.best_score
    max_attempts = 10
    score = 100

    print("\n" + "=" * 48)
    print("             NUMBER GUESSING GAME")
    print("=" * 48)
    print("I have selected a number between 1 and 100.")
    print(f"You have {max_attempts} attempts to guess it.")
    print("Scoring: 100 points minus 10 points for each wrong guess.")

    secret_number = random.randint(1, 100)  # Select only once per round
    attempts = 0
    won = False

    while attempts < max_attempts:
        remaining = max_attempts - attempts
        raw_guess = input(f"\nAttempt {attempts + 1}/{max_attempts} - Enter your guess: ").strip()

        # Validate input before counting it as an attempt.
        try:
            guess = int(raw_guess)
        except ValueError:
            print("Invalid input! Please enter a whole number.")
            continue

        if not 1 <= guess <= 100:
            print("Please enter a number between 1 and 100. This does not use an attempt.")
            continue

        attempts += 1

        if guess == secret_number:
            won = True
            score = max(0, 100 - (attempts - 1) * 10)
            print(f"Correct! You guessed the number in {attempts} attempt(s).")
            break
        elif guess < secret_number:
            print("Too low!")
        else:
            print("Too high!")

        score = max(0, 100 - attempts * 10)
        print(f"Attempts remaining: {max_attempts - attempts}")

    if not won:
        score = 0
        print(f"\nGame over! The secret number was {secret_number}.")

    print(f"Attempts used: {attempts}")
    print(f"Your score: {score}/100")

    if score > best_score:
        play_game.best_score = score
        print("New best score!")
    else:
        print(f"Best score: {play_game.best_score}/100")

    return score


play_game.best_score = 0


# -------------------- WORD COUNTER --------------------

def count_words(path="sample.txt"):
    """Read a UTF-8 text file and return its word-frequency Counter."""
    try:
        with open(path, "r", encoding="utf-8") as file:
            text = file.read().lower()
    except FileNotFoundError:
        print(f"\nFile not found: {path}")
        print("Make sure the file exists in the project folder.")
        return None
    except UnicodeDecodeError:
        print("\nCould not read the file as UTF-8 text.")
        return None
    except OSError as error:
        print(f"\nUnable to read the file: {error}")
        return None

    # Remove punctuation, split into words, and count each word.
    text = text.translate(str.maketrans("", "", string.punctuation))
    words = text.split()
    return Counter(words)


def show_word_count():
    """Display total words, unique words, and the ten most common words."""
    print("\n" + "=" * 48)
    print("                 WORD COUNTER")
    print("=" * 48)

    path = input("Enter text file path (press Enter for sample.txt): ").strip()
    if not path:
        path = "sample.txt"

    counts = count_words(path)
    if counts is None:
        return

    total_words = sum(counts.values())
    unique_words = len(counts)

    print(f"\nFile: {path}")
    print(f"Total words : {total_words}")
    print(f"Unique words: {unique_words}")

    if not counts:
        print("\nThe file is empty or contains no words.")
        return

    print("\nTop 10 most common words")
    print("-" * 24)
    print(f"{'WORD':<15}{'COUNT':>7}")
    print("-" * 24)
    for word, frequency in counts.most_common(10):
        print(f"{word:<15}{frequency:>7}")
    print("-" * 24)


# -------------------- MAIN MENU --------------------

def main():
    """Run the project menu until the user chooses Quit."""
    while True:
        print("\n" + "=" * 48)
        print("       NUMBER GUESSING GAME & WORD COUNTER")
        print("=" * 48)
        print("1. Play the game")
        print("2. Count words in a file")
        print("3. Quit")

        choice = input("\nEnter your choice (1-3): ").strip()

        if choice == "1":
            while True:
                play_game()
                again = input("\nPlay again? (y/n): ").strip().lower()
                if again not in ("y", "yes"):
                    break
        elif choice == "2":
            show_word_count()
        elif choice == "3":
            print("\nThank you for using the project. Goodbye!")
            break
        else:
            print("Invalid choice! Please enter 1, 2, or 3.")


if __name__ == "__main__":
    main()
