import random

def generate_number():
    """
    Generate a random 4-digit number as a string.
    Leading zeros are allowed (e.g., 0452).
    """
    number = ""
    for _ in range(4):
        number += str(random.randint(0, 9))
    return number

def get_cows_and_bulls(secret, guess):
    """
    Count cows and bulls between secret and guess.
    Cows -> correct digit in correct place
    Bulls -> correct digit but wrong place
    """
    cows = 0
    bulls = 0
    
    # First check cows
    for i in range(4):
        if secret[i] == guess[i]:
            cows += 1

    # Now check bulls (same digit but wrong position)
    for i in range(4):
        if guess[i] in secret and guess[i] != secret[i]:
            bulls += 1

    return cows, bulls

def play_game():
    print("Welcome to the Cows and Bulls Game!")
    secret_number = generate_number()
    attempts = 0
    
    while True:
        guess = input("Enter a 4-digit number: ").strip()
        
        # Validate input
        if len(guess) != 4 or not guess.isdigit():
            print("Invalid input! Please enter exactly 4 digits.")
            continue
        
        attempts += 1
        cows, bulls = get_cows_and_bulls(secret_number, guess)
        
        if cows == 4:
            print(f"🎉 Congratulations! You guessed it in {attempts} attempts.")
            break
        else:
            print(f"{cows} cows, {bulls} bulls")

# Run the game
if __name__ == "__main__":
    play_game()
