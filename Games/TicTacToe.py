import random

board = ["-","-","-",
         "-","-","-",
         "-","-","-"]

currentPlayer = "x"
winner = None
gameRunning = True

# printing the game board
def printBoard(board):
    print(board[0] + " | " + board[1] + " | " + board[2])
    print("---------")
    print(board[3] + " | " +board[4]+ " | " + board[5])
    print("---------")
    print(board[6] + " | " +board[7]+ " | " + board[8])
    print("---------")

# take player input
def playerInput(board):
    while True:
        try:
            inp = int(input("Enter a number between 1-9: "))
            if inp >= 1 and inp <= 9 and board[inp-1] == "-":
                board[inp-1] = currentPlayer
                break
            else:
                print("Oops, spot already taken or invalid! Try again.")
        except ValueError:
            print("Please enter a valid number between 1 and 9.")

# check for horizontal win
def checkHorizontal(board):
    global winner
    if board[0] == board[1] == board[2] and board[0] != "-":
        winner = board[0]
        return True
    elif board[3] == board[4] == board[5] and board[3] != "-":
        winner = board[3]
        return True
    elif board[6] == board[7] == board[8] and board[6] != "-":
        winner = board[6]
        return True

# check for vertical win
def checkRow(board):
    global winner
    if board[0] == board[3] == board[6] and board[0] != "-":
        winner = board[0]
        return True
    elif board[1] == board[4] == board[7] and board[1] != "-":
        winner = board[1]
        return True
    elif board[2] == board[5] == board[8] and board[2] != "-":
        winner = board[2]
        return True

# check for diagonal win
def checkDiagnol(board):
    global winner
    if board[0] == board[4] == board[8] and board[0] != "-":
        winner = board[0]
        return True
    elif board[2] == board[4] == board[6] and board[2] != "-":
        winner = board[2]
        return True

# check for tie
def checkTie(board):
    global gameRunning
    if "-" not in board:
        print("It is a tie")
        gameRunning = False

# check win
def checkWin():
    global gameRunning
    if checkDiagnol(board) or checkRow(board) or checkHorizontal(board):
        print(f"The winner is {winner}")
        gameRunning = False

# switch the player
def switchPlayer():
    global currentPlayer
    if currentPlayer == "x":
        currentPlayer = "o"
    else:
        currentPlayer = "x"

# computer's move
def computer(board):
    while currentPlayer == "o":
        position = random.randint(0,8)
        if board[position] == "-":
            board[position] = "o"
            switchPlayer()

# reset game state
def resetGame():
    global board, currentPlayer, winner, gameRunning
    board = ["-"] * 9
    currentPlayer = "x"
    winner = None
    gameRunning = True

# main game loop
while True:
    while gameRunning:
        printBoard(board)
        playerInput(board)
        checkWin()
        checkTie(board)
        if not gameRunning:
            break
        switchPlayer()
        computer(board)
        checkWin()
        checkTie(board)

    printBoard(board)
    choice = input("Play again? (y/n): ").lower()
    if choice == "y":
        resetGame()
    else:
        print("Thanks for playing!")
        break
