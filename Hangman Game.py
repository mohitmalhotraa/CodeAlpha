import random

def game():
    words = ["python", "apple", "computer", "school", "orange"]

    word = random.choice(words)

    guessed = []

    chances = 6

    print("====== HANGMAN GAME ======")
    print("Guess the word one letter at a time.")

    while chances > 0:

        display = ""

        for letter in word:
            if letter in guessed:
                display += letter + " "
            else:
                display += "_ "

        print("\nWord:", display)

        if "_" not in display:
            print("Congratulations! You guessed the word.")
            break

        guess = input("Enter a letter: ").lower()

        if len(guess) != 1:
            print("Enter only one letter.")
            continue

        if guess in guessed:
            print("You already guessed that letter.")
            continue

        guessed.append(guess)

        if guess in word:
            print("Correct Guess!")
        else:
            chances -= 1
            print("Wrong Guess!")
            print("Remaining Chances:", chances)

    if chances == 0:
        print("\nGame Over!")
        print("The word was:", word)


game()