import random

word_list = ["aardvark", "baboon", "camel"]

# Choose a random word
chosen_word = random.choice(word_list)
# (You can remove this later; it's for debugging)

# Initialize display and lives
display = ["_"] * len(chosen_word)
lives = 6

print(display)
print(lives)

# Game loop

while "_" in display and lives > 0:
    guess = input("Guess a letter: ").lower()

    if guess in chosen_word:
        print("Correct!")
        for position in range(len(chosen_word)):
            if chosen_word[position] == guess:
                display[position] = guess
    else:
        lives -= 1
        print(f"Wrong. Lives left: {lives}")

    print(" ".join(display))


# End of game
if "_" not in display:
    print("You win!")
else:
    print("You lose.")


