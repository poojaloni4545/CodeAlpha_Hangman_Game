
import random

# Word categories
categories = {
    "Fruits": [
        "apple", "banana", "mango",
        "orange", "grapes", "papaya"
    ],

    "Animals": [
        "tiger", "lion", "elephant",
        "rabbit", "monkey", "giraffe"
    ],

    "Technology": [
        "python", "computer", "keyboard",
        "internet", "software", "program"
    ],

    "Sports": [
        "cricket", "football", "hockey",
        "tennis", "badminton", "basketball"
    ]
}

# Hangman drawing stages
hangman_stages = [
    """
     +---+
         |
         |
         |
        ===
    """,
    """
     +---+
     O   |
         |
         |
        ===
    """,
    """
     +---+
     O   |
     |   |
         |
        ===
    """,
    """
     +---+
     O   |
    /|   |
         |
        ===
    """,
    """
     +---+
     O   |
    /|\\  |
         |
        ===
    """,
    """
     +---+
     O   |
    /|\\  |
    /    |
        ===
    """,
    """
     +---+
     O   |
    /|\\  |
    / \\  |
        ===
    """
]

# Scoreboard
wins = 0
losses = 0

print("====================================")
print("       WELCOME TO HANGMAN GAME")
print("====================================")

# Main menu
while True:

    print("\n========== MAIN MENU ==========")
    print("1. Play Game")
    print("2. Exit")

    menu = input("\nEnter your choice: ").strip()

    if menu == "2":
        break

    elif menu == "1":

        # Category selection
        print("\nSelect a category:")

        category_names = list(categories.keys())

        for i, name in enumerate(category_names, 1):
            print(i, ".", name)

        choice = input("\nEnter category number: ").strip()

        if not choice.isdigit():
            print("Invalid choice! Please try again.")
            continue

        choice = int(choice)

        if choice < 1 or choice > len(category_names):
            print("Invalid category! Please try again.")
            continue

        selected_category = category_names[choice - 1]

        # Select random word
        secret_word = random.choice(categories[selected_category])

        guessed_letters = []
        attempts = 6

        print("\nCategory:", selected_category)
        print("Guess the hidden word!")
        print("You have 6 attempts.")

        # Main game loop
        while attempts > 0:

            display_word = ""

            for letter in secret_word:
                if letter in guessed_letters:
                    display_word += letter + " "
                else:
                    display_word += "_ "

            print("\nWord:", display_word)

            # Display hangman
            print(hangman_stages[6 - attempts])

            print("Attempts left:", attempts)
            print("Guessed letters:", guessed_letters)

            # Check winning condition
            if all(letter in guessed_letters for letter in secret_word):
                print("\nCongratulations! YOU WON!")
                wins += 1
                break

            # Take player input
            guess = input("\nEnter a letter: ").lower().strip()

            # Validate input
            if len(guess) != 1 or not guess.isalpha():
                print("Please enter only one alphabet!")
                continue

            # Check repeated letter
            if guess in guessed_letters:
                print("You already guessed this letter!")
                continue

            guessed_letters.append(guess)

            # Check guess
            if guess in secret_word:
                print("Correct guess!")
            else:
                print("Wrong guess!")
                attempts -= 1

        else:
            print("\nGAME OVER!")
            print("Correct word:", secret_word)
            losses += 1

        # Display scoreboard
        print("\n========== SCOREBOARD ==========")
        print("Total Wins:", wins)
        print("Total Losses:", losses)
        print("================================")

    else:
        print("Invalid choice! Enter 1 or 2.")

# Final result
print("\n====================================")
print("       THANK YOU FOR PLAYING!")
print("====================================")
print("Final Wins:", wins)
print("Final Losses:", losses)
print("====================================")
