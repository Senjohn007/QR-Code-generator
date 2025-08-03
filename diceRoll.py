import random

while True:
    #ask: roll the dice?
    choice = input ("Roll the dice? (y/n): ").lower()
    #if user enters 'y', roll the dice
    if choice == 'y':

        dice1 = random.randint(1, 6)  # generate first random number
        dice2 = random.randint(1, 6)  # generate second random number

        print(f'({dice1}, {dice2})')  # print the rolled numbers
    elif choice =='n':
        print("Goodbye! Thank you for playing!")  # print goodbye messag
        break 
    else:
        print("Invalid input. Please enter 'y' or 'n'.")


        #if user enters 'n', exit the loop
