import random

# List of predefined words
words = ["python", "apple", "computer", "house", "school"]

# Choose a random word
word = random.choice(words)

# Store guessed letters
guessed_letters = []

# Number of wrong guesses allowed
tries = 6

print("Welcome to Hangman Game!")

while tries > 0:
    display_word = ""

    # Show guessed letters and underscores
    for letter in word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("\nWord:", display_word)

    # Check if player guessed the word
    if "_" not in display_word:
        print("🎉 Congratulations! You guessed the word:", word)
        break

    # Take user input
    guess = input("Enter a letter: ").lower()

    # Check input
    if guess in guessed_letters:
        print("You already guessed that letter!")

    elif guess in word:
        print("Correct guess!")
        guessed_letters.append(guess)

    else:
        print("Wrong guess!")
        guessed_letters.append(guess)
        tries -= 1
        print("Tries left:", tries)

# If tries become 0
if tries == 0:
    print("\n😢 Game Over!")
    print("The word was:", word)
