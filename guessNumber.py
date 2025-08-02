import random

number_to_guess = random.randint(1, 100)  # generate a random number between 1 and 100

while True:
    try:
        guess = int(input("Guess a number between 1 and 100: "))  

        #if guessed number < number to guess

        if guess < number_to_guess:
            print("Too low")

        #if guessed number < number to guess

        elif guess > number_to_guess:
            print("Too high")

        else:
            print("Congradulations !! ,  you have guessed the number")
            break

    except ValueError:
        print("Invalid input. Please enter a valid integer.")


