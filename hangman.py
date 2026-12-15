import random

words = ["python", "apple", "computer", "mango", "banana"]
word = random.choice(words)
guessed = ["_"] * len(word)
tries = 6
used_letters = []

print("Welcome to Hangman Game!")
print("Guess the hidden word.")
print(" ".join(guessed))

while tries > 0 and "_" in guessed:
    guess = input("\nEnter a letter: ").lower()

    if guess in used_letters:
        print("You already tried this letter!")
        continue
    
    used_letters.append(guess)

    if guess in word:
        print("Correct!")
        for i in range(len(word)):
            if word[i] == guess:
                guessed[i] = guess
    else:
        tries -= 1
        print(f"Wrong! Tries left: {tries}")

    print(" ".join(guessed))
    print("Used letters:", used_letters)

if "_" not in guessed:
    print("\nYou Won! The word was:", word)
else:
    print("\nYou Lost! The word was:", word)