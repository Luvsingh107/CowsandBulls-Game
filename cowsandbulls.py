import random
from collections import Counter

MAX_ATTEMPTS = 10  # limit number of tries

def generate_number():
    """Generate a random 4-digit number as a string."""
    return ''.join(str(random.randint(0, 9)) for _ in range(4))

def get_cows_and_bulls(secret: str, guess: str) -> tuple[int, int]:
    """
    Calculate cows and bulls.
    - Cows = correct digit + correct place
    - Bulls = correct digit but wrong place
    Returns (cows, bulls).
    """
    cows = sum(1 for i in range(4) if secret[i] == guess[i])
    secret_count = Counter(secret)
    guess_count = Counter(guess)
    total_matches = sum((secret_count & guess_count).values())
    bulls = total_matches - cows
    return cows, bulls

def main():
    """Main game loop for Cows and Bulls."""
    secret = generate_number()
    attempts = 0
    print("🐮 Welcome to the Cows and Bulls Game 🎯")
    print(f"Guess the 4-digit number. You have {MAX_ATTEMPTS} attempts!\n")

    while attempts < MAX_ATTEMPTS:
        guess = input(f"Attempt {attempts + 1}/{MAX_ATTEMPTS} → Enter a 4-digit number: ").strip()
        if len(guess) != 4 or not guess.isdigit():
            print("❌ Invalid input. Enter exactly 4 digits.\n")
            continue

        attempts += 1
        cows, bulls = get_cows_and_bulls(secret, guess)

        if cows == 4:
            print(f"\n🎉 Congratulations! You guessed it in {attempts} attempts.")
            print(f"The secret number was: {secret}")
            break

        print(f"➡️ {cows} Cows, {bulls} Bulls\n")

    else:
        # Runs if while loop ends without a correct guess
        print("\n😢 Out of attempts! Better luck next time.")
        print(f"The secret number was: {secret}")

if __name__ == "__main__":
    main()
