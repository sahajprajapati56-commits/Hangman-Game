import random

words = (
    # Everyday & food
    "apple", "banana", "orange", "mango", "coconut", "avocado", "cinnamon", "espresso",
    # Nature & weather
    "monsoon", "desert", "glacier", "volcano", "eclipse", "thunder", "canyon", "horizon",
    # Tech, coding & math
    "algorithm", "pointer", "matrix", "recursion", "binary", "compiler", "vector", "stack",
    # Hardware & makers
    "circuit", "sensor", "capacitor", "breadboard", "chassis", "actuator", "filament", "voltage",
    # Music & arts
    "fretboard", "riff", "tempo", "harmony", "acoustic", "chorus", "sketch", "canvas",
)

hangman_art = {
    0: ("   ",
        "   ", 
        "   "),

    1: (" o ", 
        "   ", 
        "   "),

    2: (" o ", 
        " | ", 
        "   "),

    3: (" o ", 
        "/| ", 
        "   "),

    4: (" o ", 
        "/|\\", 
        "   "),

    5: (" o ", 
        "/|\\", 
        "/  "),

    6: (" o ", 
        "/|\\", 
        "/ \\")
}


def display_man(guesses):
    print("\n************")
    for line in hangman_art[guesses]:
        print(line)
    print("************\n")


def display_hint(hint):
    print(" ".join(hint))


def main():
    guesses = 0
    answer = random.choice(words)
    hint = ["_"] * len(answer)
    guessed_letters = set()

    while True:
        display_man(guesses)
        display_hint(hint)

        guess = input("Guess a letter : ").strip().lower()

        if len(guess) != 1 or not guess.isalpha():
            print("Invalid Guess")
            continue

        if guess in guessed_letters:
            print(f"{guess} is already guessed")
            continue

        guessed_letters.add(guess)

        if guess in answer:
            for idx in range(len(answer)):
                if answer[idx] == guess:
                    hint[idx] = guess
        else:
            guesses += 1

        if "_" not in hint:
            display_man(guesses)
            display_hint(hint)
            print(f"The correct word was {answer}")
            print("\nYOU WIN\n")
            play_again = input("Do you want to play again(Y/N) : ").upper().strip()
            if play_again != "Y":
                break
            guesses = 0
            answer = random.choice(words)
            hint = ["_"] * len(answer)
            guessed_letters.clear()
            continue

        if guesses == 6:
            display_man(guesses)
            print(f"\nThe correct word was {answer}\n")
            print("******************")
            print("!!! GAME OVER !!!")
            print("******************\n")

            play_again = input("Do you want to play again(Y/N) : ").upper().strip()
            if play_again != "Y":
                break

            guesses = 0
            answer = random.choice(words)
            hint = ["_"] * len(answer)
            guessed_letters.clear()


if __name__ == "__main__":
    main()