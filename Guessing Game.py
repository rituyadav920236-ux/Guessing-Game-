import random

def start_game():
    # 1. Generate a random number between 1 and 100
    secret_number = random.randint(1, 100)
    attempts = 0
    guess = None

    print("--- Welcome to the Number Guessing Game! ---")
    print("I'm thinking of a number between 1 and 100.")

    # 2. Ask user to guess until correct
    while guess != secret_number:
        try:
            guess = int(input("Enter your guess: "))
            attempts += 1 # Bonus: Count the attempt

            # 3. Show hints
            if guess < secret_number:
                print("Too low! Try again.")
            elif guess > secret_number:
                print("Too high! Try again.")
            else:
                print(f"🎉 Correct! You found it in {attempts} attempts.")
        
        except ValueError:
            print("Please enter a valid whole number.")

if __name__ == "__main__":
    start_game()