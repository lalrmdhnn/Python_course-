import random

def greeting():

  print("Welcome to the word guessing game!")

word_list = ["Hello", "World", "Python", "Programming"]
tuple_words = tuple(word_list)
display_word = []

greeting()
random_word = random.choice(word_list)

for char in random_word:
  display_word += "_"
print(display_word)

game_over = False
tries = len(random_word) + 3

while not game_over and tries > 0:

  guess_letter = input("Guess a letter: ").lower()

  for position in range(len(random_word)):
    letter = random_word[position].lower()
    if letter == guess_letter:
      display_word[position] = random_word[position]
      print(display_word)
  if guess_letter not in random_word.lower():
    tries -= 1
    print (f"Wrong guess! You have {tries} tries left.")
    print(display_word)

  if "_" not in display_word:
    game_over = True
    print("Congratulations! You guessed the word!")

