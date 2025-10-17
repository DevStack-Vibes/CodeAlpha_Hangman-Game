import random

def play_hangman():
    """
    A simple text-based Hangman game.
    """
    # 1. Predefined list of words
    word_list = ["PYTHON", "HANGMAN", "PROGRAM", "CODING", "RANDOM"]
    
    # Select a word and convert it to uppercase for consistency
    secret_word = random.choice(word_list)
    word_length = len(secret_word)
    
    # Initialize game state
    guessed_letters = set()
    incorrect_guesses = 0
    max_incorrect_guesses = 6
    
    # Create the display for the word (e.g., P _ T H _ N)
    display_word = ["_"] * word_length
    
    print("Welcome to Hangman!")
    print(f"The word has {word_length} letters.")
    print("You have a maximum of 6 incorrect guesses.")
    print("-" * 30)

    # 2. Main Game Loop (while loop)
    while incorrect_guesses < max_incorrect_guesses and "".join(display_word) != secret_word:
        
        # Display current game state
        print("\n" + " ".join(display_word))
        print(f"Incorrect guesses left: {max_incorrect_guesses - incorrect_guesses}")
        print(f"Guessed letters: {sorted(list(guessed_letters))}")
        
        # Get player input
        guess = input("Guess a letter: ").upper()
        
        # Input Validation and Processing (if-else)
        if len(guess) != 1 or not 'A' <= guess <= 'Z':
            print("Invalid input. Please enter a single letter (A-Z).")
            continue
            
        if guess in guessed_letters:
            print("You already guessed that letter!")
            continue

        # Add the valid guess to the set of guessed letters
        guessed_letters.add(guess)
        
        # Check if the guess is in the secret word
        if guess in secret_word:
            print(f"Good guess! '{guess}' is in the word.")
            
            # Update the display word
            for i in range(word_length):
                if secret_word[i] == guess:
                    display_word[i] = guess
        else:
            incorrect_guesses += 1
            print(f"Sorry, '{guess}' is NOT in the word. Strike {incorrect_guesses}!")
            
    # Game End (Post-loop)
    print("-" * 30)
    
    if "".join(display_word) == secret_word:
        print(f"🎉 CONGRATULATIONS! You won!")
        print(f"The word was: {secret_word}")
    else:
        # The only way to exit the loop without winning is by reaching max incorrect guesses
        print("💀 GAME OVER! You ran out of guesses.")
        print(f"The word was: {secret_word}")

# Start the game
if __name__ == "__main__":
    play_hangman()
