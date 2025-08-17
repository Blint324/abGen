# Import random and os libraries
import random
import os

# Clear the screen for beautys sake
os.system("clear")

# Define possible letters
vowels = ["a", "u", "o", "i", "e"]
consonants = ["b", "m", "d", "q", "w", "s", "v", "x", "t", "h"]

# Define word
word = ""

# Roll root & construct it
root = []

for num in range(random.randint(3, 5)):
    root.append(random.choice(consonants))
    print("".join(root))
print("")

# Fill in vowels
vowelNum = 0
for char in root:
    word = word + root[vowelNum]
    word = word + random.choice(vowels)
    vowelNum = vowelNum + 1
    print(word)
