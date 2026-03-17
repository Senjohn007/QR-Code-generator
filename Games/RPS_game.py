import random

ROCK ='r'
SISSORS ='s'
PAPER = 'p'
emojis = {ROCK :'🗻' , SISSORS: '⚔️' ,PAPER :'📃'}
choices = tuple(emojis.keys())

def get_user_choice():
    while True:
        my_choice = input("Rock , Paper or Sissors (r/p/s):").lower()

        if my_choice in choices:
            return my_choice
        else:
            print("Invalid choice, Enter a valid choice")

def display_choices(my_choice , computer_choice): 
        print(f"you choose {emojis[my_choice]}")
        print(f"computer choose{emojis[computer_choice]}")

def determine_winner(my_choice, computer_choice):

        if my_choice == computer_choice:
            print("It's a tie, same choice")

        elif ((my_choice == ROCK and computer_choice == SISSORS) 
            or (my_choice == SISSORS and computer_choice ==PAPER) 
            or (my_choice == PAPER and computer_choice == ROCK)):
            print("you win , you have beaten the computer")

        else:
            print("You lose, computer won over you")
def play_game():
    while True:
        my_choice = get_user_choice()
        computer_choice = random.choice(choices)

        display_choices(my_choice, computer_choice)
        determine_winner(my_choice, computer_choice)

        should_continue = input("Do you want to continue(y/n):").lower()
        if should_continue == 'n':
            print("Thank you for playing")
            break 
     
play_game()           


    


# if my_choice == 'r' and computer_choice == 'p':
#             print("you lose! paper covers rock.")
# elif my_choice == 'r' and computer_choice == 's':
#             print("you win! rock crushes sissors.")
# elif my_choice == 'r' and computer_choice == 'r':
#             print("It's a tie! both choose rock.")
# elif my_choice =='p' and computer_choice == 's':
#             print("you lose! sissors cut paper")
# elif my_choice == 'p' and computer_choice == 'r':
#             print("you win! paper covers rock.")
# elif my_choice == 'p' and computer_choice == 'p':
#             print("It's a tie! both choose paper.")
# elif my_choice == 's' and computer_choice == 'p':
#             print("you win! sissors cut paper") 
# elif my_choice == 's' and computer_choice == 'r':
#             print("you lose! rock crushes sissors")
# elif my_choice == 's' and computer_choice == 's':
#             print("It's a tie both choose rock") 
   
        




