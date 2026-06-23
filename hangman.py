import random

# List of 5 predefined words
words = ["python", "hangman", "computer", "programming", "keyboard"]

def display_word(word, guessed_letters):
    display = ""
    for letter in word:
        if letter in guessed_letters:
            display += letter + " "
        else:
            display += "_ "
    return display.strip()

def display_hangman(wrong_guesses):
    stages = [
        """
           -----
           |   |
               |
               |
               |
               |
        ==========""",
        """
           -----
           |   |
           O   |
               |
               |
               |
        ==========""",
        """
           -----
           |   |
           O   |
           |   |
               |
               |
        ==========""",
        """
           -----
           |   |
           O   |
          /|   |
               |
               |
        ==========""",
        """
           -----
           |   |
           O   |
          /|\\  |
               |
               |
        ==========""",
        """
           -----
           |   |
           O   |
          /|\\  |
          /    |
               |
        ==========""",
        """
           -----
           |   |
           O   |
          /|\\  |
          / \\  |
               |
        ==========""",
    ]
    return stages[wrong_guesses]

def hangman():
    print("=" * 40)
    print("       WELCOME TO HANGMAN GAME!")
    print("=" * 40)

    word = random.choice(words)
    guessed_letters = []
    wrong_guesses = 0
    max_wrong = 6

    print(f"\nThe word has {len(word)} letters. Good luck!\n")

    while wrong_guesses < max_wrong:
        print(display_hangman(wrong_guesses))
        print(f"\nWord: {display_word(word, guessed_letters)}")
        print(f"Wrong guesses left: {max_wrong - wrong_guesses}")

        if guessed_letters:
            print(f"Letters guessed: {', '.join(sorted(guessed_letters))}")

        # Check if player has won
        if all(letter in guessed_letters for letter in word):
            print(f"\n🎉 Congratulations! You guessed the word: '{word}'")
            break

        # Get player input
        guess = input("\nEnter a letter: ").lower().strip()

        # Validate input
        if len(guess) != 1 or not guess.isalpha():
            print("❌ Please enter a single letter only.")
            continue

        if guess in guessed_letters:
            print(f"⚠️  You already guessed '{guess}'. Try a different letter.")
            continue

        guessed_letters.append(guess)

        if guess in word:
            print(f"✅ Good guess! '{guess}' is in the word.")
        else:
            wrong_guesses += 1
            print(f"❌ Wrong! '{guess}' is not in the word.")

    else:
        print(display_hangman(wrong_guesses))
        print(f"\n💀 Game Over! The word was: '{word}'")

    # Ask to play again
    play_again = input("\nPlay again? (yes / no): ").lower().strip()
    if play_again == "yes":
        hangman()
    else:
        print("\nThanks for playing! Goodbye 👋")

# Run the game
if __name__ == "__main__":
    hangman()
