import random

words = ['apple', 'banana', 'grapes', 'mango', 'cherry']
word = random.choice(words)
guessed = ['_'] * len(word)
attempts = 6
used = []
print("🎮 Welcome to Hangman!")

while attempts > 0 and ''.join(guessed) != word:
    print("\nWord:", ' '.join(guessed))
    print("Used:", ' '.join(used))
    print("Attempts left:", attempts)

    guess = input("Enter a letter: ").lower()

    if not guess.isalpha() or len(guess) != 1 or guess in used:
        print("❗ Invalid or already used letter.")
        continue

    used.append(guess)

    if guess in word:
        for i, ch in enumerate(word): # enumerate gives index and character
            if ch == guess:
                guessed[i] = guess
        print("✅ Correct!")
    else:
        attempts -= 1
        print("❌ Wrong!")

if ''.join(guessed) == word:
    print("\n🎉 You won! The word was:", word)
else:
    print("\n You lost! The word was:", word)
