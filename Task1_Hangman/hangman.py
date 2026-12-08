import random

WORDS = ["python", "program", "computer", "keyboard", "database", "network"]

STAGES = [
"\n  +---+\n  |   |\n      |\n      |\n      |\n      |\n=========",
"\n  +---+\n  |   |\n  O   |\n      |\n      |\n      |\n=========",
"\n  +---+\n  |   |\n  O   |\n  |   |\n      |\n      |\n=========",
"\n  +---+\n  |   |\n  O   |\n /|   |\n      |\n      |\n=========",
"\n  +---+\n  |   |\n  O   |\n /|\\  |\n      |\n      |\n=========",
"\n  +---+\n  |   |\n  O   |\n /|\\  |\n /    |\n      |\n=========",
"\n  +---+\n  |   |\n  O   |\n /|\\  |\n / \\  |\n      |\n=========",
]

def play():
    word = random.choice(WORDS)
    guessed = set()
    mistakes = 0
    while mistakes < 6:
        shown = " ".join(c if c in guessed else "_" for c in word)
        print(STAGES[mistakes])
        print(shown)
        print("Guessed:", " ".join(sorted(guessed)))
        if "_" not in shown:
            print("You won!")
            return
        g = input("Guess a letter: ").lower()
        if len(g) != 1 or not g.isalpha():
            print("Enter one letter only.")
            continue
        if g in guessed:
            print("Already guessed. No penalty.")
            continue
        guessed.add(g)
        if g not in word:
            mistakes += 1
            print("Wrong!")
    print(STAGES[6])
    print("You lost! The word was:", word)

play()