import random
from msvcrt import getwch, kbhit


def player_hand():

    while True:
        key = getwch().lower()
            
        if key in ["1", "r"]:
            return "rock"  
        elif key in ["2", "p"]:
            return "scissors"
        elif key in ["3", "s"]:
            return "paper"
        elif key == "q":
            return "q"
        elif key == "n":
            return "n"
        else:
            print("\nFel tangent, försök igen.")



def game_hand():
    choices = ["rock", "paper", "scissors"]
    return random.choice(choices)

def get_ascii(hand):
     
    if hand == "rock":
        return ROCK
    elif hand == "scissors":
        return SCISSORS
    elif hand == "paper":
        return PAPER
    


def show_both_hands(player, computer):
    
    print("\nDU:\n")

    if player == "rock":
        print(ROCK)

    elif player == "scissors":
        print(SCISSORS)

    elif player == "paper":
        print(PAPER)
    
    

    print("\nDATOR:\n")

    if computer == "rock":
        print(ROCK)

    elif computer == "scissors":
        print(SCISSORS)

    elif computer == "paper":
        print(PAPER)
    


def game_logic(player, computer):
    if player == computer:
        return "draw"
    elif player == "rock" and computer == "scissors":
        return "win"
    elif player == "scissors" and computer == "paper":
        return "win"
    elif player == "paper" and computer == "rock":
        return "win"
    
    else:
        return "loss"





ROCK ="""
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
"""


SCISSORS = """
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
"""

PAPER = """
     _______
 ---'   ____)____
           ______)
           _______)
          _______)
 ---.__________)'
"""


def show_start_screen():

    print("""
======================================
VÄLKOMMEN TILL STEN SAX PÅSE!
====================================== 
Välj Sten(1), Sax(2) eller Påse(3)
          
N = Nytt Spel  Q = Avsluta Spelet
======================================
""")

def wait_for_key():
    getwch()