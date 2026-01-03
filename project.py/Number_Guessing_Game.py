# Write a program to have the computer randomly select a number between 1 and
# 100, and then prompt the player to guess the number. The program should give
# hints if the guess is too high or too low

# ------flow of the program-----
# let computer select a number between 1-100 = secret
# ask: player to guess the number.
#       if no_guess < secret:
#       too low
#       if no_guess > secret:
#       too high
#       else:
    #   congrats !
# invalid input 

# ----------------improvements------------
# • Allow the user to specify the minimum and maximum values for the number
# range before the game starts. This gives the player more control over the
# difficulty level.

# • Implement a feature that limits the number of guesses a player can make. If
# the player runs out of attempts, the game should end, and the correct number
# should be revealed.  (Done)

# • Add a feature that keeps track of the fewest attempts it took to guess the
# number correctly. The program should display this "best score" at the end of
# each game. 

import random

def check_no(number_guess,secret_no,count):
    if number_guess < secret_no:
        print("Too Low! Try Again.")
        return False
    elif number_guess > secret_no:
        print("Too High! Try Again.")
        return False
    else:
        print(f"Congratulations ! You guessed the number in {count} attempts.")
        return True



count=0
max_chances=5
secret_no=random.randint(1,100)
while True:
    try:
        number_guess=int(input("Guess the number between (1-100):"))
        if number_guess<=0 or number_guess>100:
            print("Invalid number ! , please enter number between (1-100).")
        else:
            count+=1
            if count>=max_chances:
                print("Your chances completed , Try Again later.")
                break
            if check_no(number_guess,secret_no,count):
                break
            
    except ValueError:
        print("Invalid input ! , please enter a valid input between (1-100).")


    



