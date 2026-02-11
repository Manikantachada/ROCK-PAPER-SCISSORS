# rock,paper,scissors game

import random

option = ["ROCK" ,"PAPER" ,"SCISSORS" ]

is_runnning  = True
print("---------THE ROCK🪨  PAPER📃 SCISSORS✂️---------")
print(f"Your option is : {option}")
while  is_runnning:
    player = None
    computer = random.choice(option)

    while player not in option:
     player = input("Enter a choice :  ")

    print(f"player : {player}")
    print(f"computer : {computer}")

    if player == computer:
     print("It's a tie")
    elif player == "ROCK" and computer == "SCISSORS":
     print("YOU WIN😎")
    elif player == "SCISSORS" and computer == "PAPER":
     print("YOU WIN😎")
    elif player == "PAPER" and computer == "ROCK":
     print("YOU WIN😎")

    else:
     print("YOU LOSS😫")

    if not  input("Play again ? (y/n) : ").lower() == "y" :
       
        is_runnning = False

print("THANK FOR PLAYING")