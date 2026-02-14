import random

words = ['london', 'nottingham', 'bristol', 'cardiff', 'sheffield', 'glasgow',
         'boston', 'liverpool', 'manchester', 'edinburgh', 'birmingham', 'brighton']

hangman_stages = [
    """
       ------
       |    |
       |
       |
       |
       |
    --------
    """,
    """
       ------
       |    |
       |    O
       |
       |
       |
    --------
    """,
    """
       ------
       |    |
       |    O
       |    |
       |
       |
    --------
    """,
    """
       ------
       |    |
       |    O
       |   /|
       |
       |
    --------
    """,
    """
       ------
       |    |
       |    O
       |   /|\\
       |
       |
    --------
    """,
    """
       ------
       |    |
       |    O
       |   /|\\
       |   /
       |
    --------
    """,
    """
       ------
       |    |
       |    O
       |   /|\\
       |   / \\
       |
    --------
    """
]


def play_hangman():
    word = random.choice(words)
    guessed_letters = []
    wrong_guesses = 0
    max_wrong = 6

    print("Welcome to Hangman Game!")
    print("Try to guess the city name in the UK letter by letter.")
    print(f"The word has {len(word)} letters.\n")

    while wrong_guesses < max_wrong:
        print(hangman_stages[wrong_guesses])

        display = ""
        for letter in word:
            if letter in guessed_letters:
                display += letter + " "
            else:
                display += "_ "

        print("Word:", display)
        print(f"Wrong guesses: {wrong_guesses}/{max_wrong}")

        if "_" not in display:
            print("\n Congratulations! You won!")
            print(f"The word was: {word}")
            break

        guess = input("\nGuess a letter: ").lower()

        if len(guess) != 1 or not guess.isalpha():
            print("Please enter only one letter!")
            continue

        if guess in guessed_letters:
            print("You already guessed that letter!")
            continue

        guessed_letters.append(guess)

        if guess in word:
            print(f"✓ Correct! '{guess}' is in the word.")
        else:
            wrong_guesses += 1
            print(f"✗ Wrong! '{guess}' is not in the word.")

    if wrong_guesses == max_wrong:
        print(hangman_stages[wrong_guesses])
        print("\n Game Over! You lost!")
        print(f"The word was: {word}")

    play_again = input("\nDo you want to play again? (yes/no): ").lower()
    if play_again == "yes" or play_again == "y":
        print("\n" + "=" * 40 + "\n")
        play_hangman()
    else:
        print("Thanks for playing! Goodbye!")

play_hangman()
