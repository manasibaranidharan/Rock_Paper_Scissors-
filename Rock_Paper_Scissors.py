
import random

Rock = '''
_______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
'''


Paper='''
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
'''


Scissors = '''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
'''

game_images=[Rock, Paper, Scissors]
print("Welcome to the Rock, Paper and Scissors Game!")
print("---------------------------------------------")
print("\n")
user_choice=int(input("Choose 0 for Rock, 1 for Paper and 2 for Scissors\n"))
if user_choice>=0 and user_choice<=2:
    print("You Chose:")
    print(game_images[user_choice])

computer_choice= random.randint(0, 2)
print("Computer chose:")
print(game_images[computer_choice])

if user_choice>=3 or user_choice<0:
    print("You have typed an invalid number, you lose!")

elif computer_choice==2 and user_choice==0:
    print("You Win!")
elif computer_choice==0 and user_choice==2:
    print("You Lose!")

elif computer_choice > user_choice:
    print("You Lose!")
elif computer_choice < user_choice:
    print("You Win!")

elif computer_choice == user_choice:
    print("That was a draw, try again!")


