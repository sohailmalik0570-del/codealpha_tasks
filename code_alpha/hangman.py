import random

WORDS = ["python", "coding", "intern", "github", "script"]
MAX_WRONG_GUESSES = 6


def play_hangman():
  secret_word = random.choice(WORDS)
  guessed_letters = set()
  wrong_guesses = 0

  print("=== Welcome to Hangman ===")
  print(f"You have {MAX_WRONG_GUESSES} incorrect guesses allowed.\n")

  while wrong_guesses < MAX_WRONG_GUESSES:
    display_word = " ".join(
        letter if letter in guessed_letters else "_" for letter in secret_word
    )
    print(f"Word: {display_word}")
    print(
        f"Wrong guesses left: {MAX_WRONG_GUESSES - wrong_guesses} | Used:"
        f" {', '.join(sorted(guessed_letters)) or 'None'}"
    )

    if "_" not in display_word:
      print(f"\nCongratulations! You guessed the word '{secret_word}'!")
      return

    guess = input("Guess a single letter: ").strip().lower()

    if len(guess) != 1 or not guess.isalpha():
      print("Please enter a valid single letter (a-z).\n")
      continue

    if guess in guessed_letters:
      print("You already guessed that letter. Try another one.\n")
      continue

    guessed_letters.add(guess)

    if guess in secret_word:
      print("Good guess!\n")
    else:
      wrong_guesses += 1
      print("Wrong guess!\n")

  print(f"\nGame over! The word was '{secret_word}'.")


if __name__ == "__main__":
  play_hangman()
