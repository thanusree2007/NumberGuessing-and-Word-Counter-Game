
import random
import string


# PART 1: NUMBER GUESSING GAME

def number_game():

    print("\n===== NUMBER GUESSING GAME =====")

    secret_number = random.randint(1, 100)

    attempts = 0

    while True:

        guess = int(input("Guess a number (1-100): "))

        attempts += 1

        if guess == secret_number:

            print("Congratulations! Correct Guess!")
            break

        elif guess < secret_number:

            print("Too Low! Try Again.")

        else:

            print("Too High! Try Again.")

    # Scoring system

    if attempts <= 3:
        score = 100

    elif attempts <= 5:
        score = 80

    elif attempts <= 8:
        score = 50

    else:
        score = 20

    print("Total Attempts:", attempts)
    print("Your Score:", score)


# PART 2: WORD COUNTER

def word_counter():

    print("\n===== WORD COUNTER =====")

    try:

        with open("sample.txt", "r") as file:

            content = file.read()

        # Convert text into lowercase

        content = content.lower()

        # Remove punctuation

        content = content.translate(
            str.maketrans("", "", string.punctuation)
        )

        # Split text into words

        words = content.split()

        # Dictionary for word frequency

        frequency = {}

        for word in words:

            if word in frequency:

                frequency[word] += 1

            else:

                frequency[word] = 1

        # Display results

        print("\nTotal Words:", len(words))

        print("\nWord Frequency:")

        for word, count in frequency.items():

            print(word, ":", count)

    except FileNotFoundError:

        print("Error: sample.txt file not found!")


# PART 3: MAIN MENU

def main():

    while True:

        print("\n===== MAIN MENU =====")

        print("1. Number Guessing Game")
        print("2. Word Counter")
        print("3. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":

            number_game()

        elif choice == "2":

            word_counter()

        elif choice == "3":

            print("Thank you for using the program!")
            break

        else:

            print("Invalid Choice! Please try again.")


# Execute main function

main()
