import random
from words import words



def choose_word():
    return random.choice(words)



def check_guess(secret, guess):
    result = []
    for i in range(5):
        if guess[i] == secret[i]:
            result.append(guess[i])
        elif guess[i] in secret:
            result.append("*")
        else:
            result.append("_")
    return " ".join(result)



def is_valid_guess(guess):
    if len(guess) != 5:
        return False
    if not guess.isalpha():
        return False
    return True