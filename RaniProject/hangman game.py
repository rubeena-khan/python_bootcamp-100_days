# https://appbrewery.github.io/python-day7-demo/
# this link will get you to the game by Angela
# https://hangmanwordgame.com/     # you can play the game online
# learn to draw the flowchart for your problem

# program to build a game of hangman
#todo randomly choose a word from a word list and assign it to variable called chosen word and print it
import random
word_list=["advocate", "baboon", "amoeba"]
chosen_word=random.choice(word_list)
print(chosen_word)

# todo ask the user to guess the letter and assign their answer to variable guess make guess lowercase
#todo let user guess a letter and then add it to the variable guess in lower case

guess=input("guess a letter \n").lower()           # to just match users input with our list of words
#print(guess)

#todo create the placeholder with the same number of blanks as the chosen word
# todo check if the letter in the letter is one of the from chosen word print right if it is and wrong if it is not

# we need to create a ______ placeholder on output screen to show user how many number of letters are the in chosen word
placeholder =""
word_length=len(chosen_word)
for position in range(word_length):
    placeholder += "_"
print(placeholder)

# todo create the display that puts letter in right position and _ in rest of positions
display= ""


for letter in chosen_word:
    if letter==guess:
        display+=letter
    else:
        display+="_"
print(display)

# replacing the blank with letters in chosen word
# creating the string where guess ketter will replece with leters and unguess letters will display as blank

