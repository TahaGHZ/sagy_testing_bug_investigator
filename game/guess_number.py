import random


def main():
    secret = random.randint(1, 20)
    attempts = 0

    print("Welcome to Guess the Number!")
    print("I'm thinking of a number between 1 and 20.")

    while True:
        guess = input("Enter your guess: ").strip()
        if not guess.isdigit():
            print("Please enter a valid number.")
            continue

        guess_num = int(guess)
        attempts += 1

        if guess_num < secret:
            print("Too low!")
        elif guess_num > secret:
            print("Too high!")
        else:
            print(f"Correct! You guessed it in {attempts} attempts.")
            break


if __name__ == "__main__":
    main()
