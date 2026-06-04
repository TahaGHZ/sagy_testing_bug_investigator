import random


def play_guess_the_number():
    secret = random.randint(1, 20)
    attempts = 0

    print("\n=== Guess the Number ===")
    print("I'm thinking of a number between 1 and 20.")
    print("Type a number and press Enter. Type 'q' to quit the round.\n")

    while True:
        guess = input("Your guess: ").strip().lower()

        if guess in {"q", "quit", "exit"}:
            print("Leaving the current round. Returning to the main menu.\n")
            return

        if not guess.isdigit():
            print("Invalid input. Please enter a whole number between 1 and 20, or 'q' to quit.")
            continue

        guess_num = int(guess)
        if not 1 <= guess_num <= 20:
            print("Out of range. Choose a number from 1 to 20.")
            continue

        attempts += 1

        if guess_num < secret:
            print("Too low — try a higher number.")
        elif guess_num > secret:
            print("Too high — try a lower number.")
        else:
            print(f"Correct! You found the number in {attempts} attempts.\n")
            return


def show_menu():
    print("=== Sagy.ai Game Menu ===")
    print("1) Play Guess the Number")
    print("2) Help")
    print("3) Exit")


def show_help():
    print("\nHelp")
    print("- Select option 1 to start the game.")
    print("- During the game, enter numbers from 1 to 20.")
    print("- Enter 'q' during a round to return to the main menu.")
    print("- Select option 3 to exit the program.\n")


def main():
    print("Welcome to the Sagy.ai generated CLI game project!\n")

    while True:
        show_menu()
        choice = input("Choose an option (1-3): ").strip()

        if choice == "1":
            play_guess_the_number()
        elif choice == "2":
            show_help()
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Unknown option. Please choose 1, 2, or 3.\n")


if __name__ == "__main__":
    main()
