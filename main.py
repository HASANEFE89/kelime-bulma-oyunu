from game import choose_word, check_guess, is_valid_guess

MAX_ATTEMPTS = 5

secret = choose_word()
attempts = 0

print("Welcome to Word Guess!")
print("Guess the 5-letter word. You have", MAX_ATTEMPTS, "attempts.")
print("Legend: letter = correct position | * = wrong position | _ = not in word")
print()

while attempts < MAX_ATTEMPTS:
    guess = input("Guess the word (5 letters):\n> ").strip().lower()

    if guess == "":
        print("Input cannot be empty. Try again.")
        continue

    if not is_valid_guess(guess):
        print("Invalid input. Must be exactly 5 letters with no numbers or symbols.")
        continue

    attempts += 1
    result = check_guess(secret, guess)

    print("Result:")
    print(result)
    print()

    if guess == secret:
        print("You win!")
        break
else:
    print("Out of attempts! The word was:", secret)