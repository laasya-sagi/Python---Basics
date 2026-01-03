# Write a program that simulates rolling a pair of dice. Each time the program runs, it
# should randomly generate two numbers between 1 and 6 (inclusive), representing
# the result of each die. The program should then display the results and ask if the
# user would like to roll again.
# ------------ Flow of program ---------------
# loop
# Ask: Roll the dice?
# If user enters y:
#    Generate two random numbers.
#    print the numbers
# If user enters n:
#    we should print a msg:
#    Thankyou for playing.
# If random input:
#    print Invalid choice!
#    ask again


# ------------ Basic--------------

# import random

# def dice_roll():
#         dice_1=random.randint(1,6)
#         dice_2=random.randint(1,6)
#         print(f"({dice_1},{dice_2})")


# while True:
#     choice = input("Roll the Dice ? (y/n):").lower()
#     if choice == "y":
#         dice_roll()
#     elif choice == "n":
#         print("Thanks for playing!")
#         break
#     else:
#         print("Invalid choice!")


# -------------improve code--------------
# Optional Enhancements
# • Modify the program so the user can specify how many dice they want to roll.
# • Add a feature that keeps track of how many times the user has rolled the dice
# during the session. This will require a counter that increments each time the
# dice are rolled.

import random


def dice_roll(roll_no):
    res = []
    for i in range(roll_no):
        dice = random.randint(1, 6)
        res.append(dice)
    print(f"Result:{res}")


# actual code

while True:
    try:
        roll_no = int(input("Enter how many Dices you want to roll :"))
        if roll_no<=0:
            print("Invalid !, please enter positive value.")
        else:
            break
    except ValueError:
        print("Invalid input ! please enter a number.")


count = 0
while True:
    choice = input("Roll the Dice ? (y/n):").lower()
    if choice == "y":
        dice_roll(roll_no)
        count += 1
    elif choice == "n":
        print(f"You rolled the Dice for {count} times.")
        print("Thanks for playing!")
        break
    else:
        print("Invalid choice!")
