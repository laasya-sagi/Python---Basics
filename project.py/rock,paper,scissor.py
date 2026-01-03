# Rock , Paper , Scissors 
# flow
# your choice - computer choice
# paper - rock =you win
# paper - sci = com win
# paper - paper = draw

# rock - rock = draw
# rock - paper = com win
# rock - sci = you win

# sci - sci = draw
# sci - paper = you win
# sci - rock = comp win
# ✂️🪨🧻

import random
def r_p_s(choice,draw_count,your_count,com_count):
        if choice=="r":
                your_choice="rock"
        elif choice=="p":
                your_choice="paper"
        elif choice=="s":
                your_choice="scissors"
        else:
                print("Invalid choice!")
                return draw_count,your_count,com_count
        
        print("your choice:",your_choice)
        options=["rock","paper","scissors"]
        com_choice=random.choice(options)
        print("computer choice:",com_choice)
        if (your_choice=="paper" and com_choice=="rock") or (your_choice=="rock" and com_choice=="scissors") or (your_choice=="scissors" and com_choice=="paper") :
                print("You win")
                your_count+=1
        elif (your_choice=="paper" and com_choice=="scissors") or (your_choice=="rock" and com_choice=="paper") or (your_choice=="scissors" and com_choice=="rock"):
                print("Computer win")
                com_count+=1
        elif (your_choice=="paper" and com_choice=="paper") or (your_choice=="rock" and com_choice=="rock") or (your_choice=="scissors" and com_choice=="scissors") :
                print("Draw")
                draw_count+=1
        
        return draw_count,your_count,com_count



def show_options():
        print("1.Rock - r\n2.Paper - p\n3.Scissors - s\n")

# Actual code
your_count=0
com_count=0
draw_count=0
show_options()
while True:
        for _ in range(1,6):
                choice=input("Rock , Paper ,Scissors? (r,p,s):").lower()
                if choice in ['r','s','p']:
                        draw_count,your_count,com_count=r_p_s(choice,draw_count,your_count,com_count)
                else:
                        print("Invalid choice !")

        print("\nscores:")
        print("Your Score -",your_count)
        print("Computer Score -",com_count)
        print("Draw Cases -",draw_count)
        if your_count>com_count:
                print("You Won The Game.")
        elif com_count>your_count:
                print("Computer Won The Game \n Try Again.")
        else:
                print("Its a Draw Game.")
        

        while True:
                play_again=input("Do you want to play again?(y/n):").lower()
                if play_again=="y":
                        break
                elif play_again=="n":
                        print("Thanks for playing .")
                        exit()
                else:
                        print("please enter only 'y' or 'n' .")

