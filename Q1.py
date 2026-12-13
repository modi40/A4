import random

words = ["python", "computer", "science", "program"]
word = random.choice(words)
guessed = ""
attempts = 6

while attempts > 0:
    display = ""
    for letter in word:
        if letter in guessed:
            display += letter
        else:
            display += "_"
    print("Word:", display)
    if display == word:
        print("You won!")
        break
    ch = input("Guess an alphabet: ").lower()
    if len(ch) != 1 or not ch.isalpha():
        print("Enter one alphabet")
        continue
    if ch in guessed:
        print("Already guessed")
        continue
    guessed += ch
    if ch not in word:
        attempts -= 1
        print("Wrong guess. Attempts left:", attempts)
else:
    print("You lost. Word was:", word)
