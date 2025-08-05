import random

# 1. List of predefined words
words = ['apple', 'train', 'mouse', 'house', 'plant']

# 2. Pick a random word
chosen_word = random.choice(words)
word_length = len(chosen_word)

# 3. Initialize game state
guessed_letters = ['_'] * word_length
guessed_chars = []
max_attempts = 6
wrong_guesses = 0

print("🎮 Welcome to Hangman!")
print("Guess the word:", ' '.join(guessed_letters))

# 4. Main game loop
while wrong_guesses < max_attempts and '_' in guessed_letters:
    guess = input("Enter a letter: ").lower()

    if not guess.isalpha() or len(guess) != 1:
        print("❗ Please enter a single valid letter.")
        continue

    if guess in guessed_chars:
        print("🔁 You already guessed that letter.")
        continue

    guessed_chars.append(guess)

    if guess in chosen_word:
        print(" Good guess!")
        for i in range(word_length):
            if chosen_word[i] == guess:
                guessed_letters[i] = guess
    else:
        print(" Wrong guess.")
        wrong_guesses += 1

    print("\nWord:", ' '.join(guessed_letters))
    print("Wrong guesses:", wrong_guesses, "/", max_attempts)
    print("Guessed so far:", ', '.join(guessed_chars))

# 5. Game result
if '_' not in guessed_letters:
    print("\n🎉 Congratulations! You guessed the word:", chosen_word)
else:
    print("\n💀 Game over! The word was:", chosen_word)
