import random


def number_guessing_game():
    secret_number = random.randint(1, 100)
    attempts = 0

    while True:
        guess = input("Guess a number between 1 and 100: ")

        try:
            guess = int(guess)
        except ValueError:
            print("Please enter a valid number.")
            continue

        attempts += 1

        if guess < secret_number:
            print("Too low.")
        elif guess > secret_number:
            print("Too high.")
        else:
            print(f"Correct! You got it in {attempts} attempts.")
            break


def main():
    number_guessing_game()


if __name__ == "__main__":
    main()
