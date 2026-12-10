import secrets
import string

adjectives = ['sleepy', 'slow', 'smelly', 'wet', 'fat', 'red',
              'orange', 'yellow', 'green', 'blue', 'purple', 'fluffy',
              'white', 'proud', 'brave']

nouns = ['apple', 'dinosaur', 'ball', 'toaster', 'goat', 'dragon',
         'hammer', 'duck', 'panda']

adjective = secrets.choice(adjectives)
noun = secrets.choice(nouns)
number = secrets.randbelow(1000) + 1   # από 1 έως 1000
special_char = secrets.choice(string.punctuation)

password = adjective + noun + str(number) + special_char

print(password)
