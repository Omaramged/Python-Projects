import random
import sys

def get_random_number(min_val, max_val):
    return random.randint(min_val, max_val)

def get_player_guess(prompt):
    while True:
        val = input(prompt).strip()
        if val.lower() in ('quit', 'exit'):
            print('Goodbye!')
            sys.exit(0)
        if not val.isdigit():
            print("Please enter a valid number or type 'quit' to exit.")
            continue
        try:
            number = int(val)
        except ValueError:
            print("That didn't look like a number. Try again.")
            continue
        return number

def play_once(min_val, max_val):
    secret = get_random_number(min_val, max_val)
    attempts = 0
    while True:
        guess = get_player_guess(f"Guess a number between {min_val} and {max_val}: ")
        attempts += 1
        if guess < secret:
            print('Too low.')
        elif guess > secret:
            print('Too high.')
        else:
            print(f'Correct! You guessed it in {attempts} tries.')
            break

def main():
    print('Welcome to Number Guessing Game!')
    min_val = 1
    max_val = 100
    while True:
        play_once(min_val, max_val)
        again = input('Play again? (y/n): ').strip().lower()
        if again == 'y':
            continue
        if again == 'n' or again == 'no':
            print('Thanks for playing.')
            break
        print("Please answer 'y' or 'n'.")

if __name__ == '__main__':
    main()
