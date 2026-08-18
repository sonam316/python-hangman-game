# Task 1: Hangman Game


import random

# List of 5 predefined words
words = ["python", "computer", "program", "keyboard", "developer"]

# Select a random word
secret_word = random.choice(words)

# Store guessed letters
guessed_letters = []

# Number of incorrect guesses allowed
incorrect_guesses = 6

print("===== HANGMAN GAME =====")
print("Guess the word one letter at a time!")
print("You have 6 incorrect guesses.")

# Main game loop
while incorrect_guesses > 0:

    # Display the current word
    display_word = ""

    for letter in secret_word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("\nWord:", display_word)
    print("Incorrect guesses left:", incorrect_guesses)

    # Check if the word is completely guessed
    if all(letter in guessed_letters for letter in secret_word):
        print("\nCongratulations! 🎉")
        print("You guessed the word:", secret_word)
        break

    # Take input from user
    guess = input("Enter a letter: ").lower()

    # Check for valid input
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter only one alphabet letter.")
        continue

    # Check if letter was already guessed
    if guess in guessed_letters:
        print("You already guessed this letter.")
        continue

    # Add guessed letter to the list
    guessed_letters.append(guess)

    # Check the guess
    if guess in secret_word:
        print("Correct guess! 👍")
    else:
        print("Wrong guess! ❌")
        incorrect_guesses -= 1

else:
    print("\nGame Over! 😢")
    print("The correct word was:", secret_word)