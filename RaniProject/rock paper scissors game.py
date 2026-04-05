## create rock paper scissors game
# rules :
# 1. rock wins against scissors 0 win against 2
# 2. scissors wins against paper  2 wins against 1
# 3. papers wins against rock   1 wins against 0
import random

# Rock Paper Scissors ASCII Art

# Rock
rock = """
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
"""

# Paper
paper ="""
     _______
---'    ____)____
           ______)
          _______)
         _______)
---.__________)
"""

# Scissors
Scissors="""
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
"""
game_images=[rock,paper,Scissors]

# take the users choice
users_choice= int(input("what do you choose type 0 for rock ,1 for paper ,2 for scissors \n  "))
if 0 <= users_choice <= 2:
    print(game_images[users_choice])

# automatically randomly computer choice
computer_choice = random.randint(0,2)
print(f"computer chooses :")
print(game_images[computer_choice])

if users_choice>=3 or users_choice<0:  (
    print("You typed an invalid number . you loose! "))

elif users_choice == computer_choice:
    print("Its a draw")
elif users_choice == 0 and computer_choice == 2:
    print("You win")
elif users_choice == 2 and computer_choice == 0:
    print("You lose")

elif computer_choice>users_choice:
    print("You lose")
elif users_choice>computer_choice:
    print("You win")



