#//* I added explanatory comments (in green) to the code to make it easier to understand for you my followers hehehe //*

import random

board = ["_", "_", "_",
         "_", "_", "_",
        "_", "_", "_"]
current_player = "X"
game_still_going = True
winner = None

# printing the game board
def printBoard(board):
    print(board[0] + " | " + board[1] + " | " + board[2])
    print("----------")
    print(board[3] + " | " + board[4] + " | " + board[5])
    print("----------")
    print(board[6] + " | " + board[7] + " | " + board[8])
printBoard(board)

# take player input and assign their symbol to the board
def playerInput(board):
    inp = int(input("Select a spot 1-9: "))
    if inp >= 1 and inp <= 9 and board[inp-1] == "_":
        board[inp-1] = current_player
    else:
        print("Oops, spot already taken!")

# check win or draw
def checkHorizontle(board):
    global winner
    if board[0] == board[1] == board[2] and board[0] != "_":
        winner = board[0]
        return True
    elif board[3] == board[4] == board[5] and board[3] != "_":
        winner = board[3]
        return True
    elif board[6] == board[7] == board[8] and board[6] != "_":
        winner = board[6]
        return True
    else:
        return False
    
def checkRow(board):
    global winner
    if board[0] == board[3] == board[6] and board[0] != "_":
        winner = board[0]
        return True
    elif board[1] == board[4] == board[7] and board[1] != "_":
        winner = board[1]
        return True
    elif board[2] == board[5] == board[8] and board[2] != "_":
        winner = board[2]
        return True
    else:
        return False
    
def checkDiagonal(board):
    global winner
    if board[0] == board[4] == board[8] and board[0] != "_":
        winner = board[0]
        return True
    elif board[2] == board[4] == board[6] and board[2] != "_":
        winner = board[2]
        return True
    else:
        return False
    
def checkDraw(board):
    global game_still_going
    if "_" not in board:
        printBoard(board)
        print("That has to be a draw!")
        game_still_going = False
        return True
    else:
        return False
    
def checkWin():
    global game_still_going
    if checkHorizontle(board) or checkRow(board) or checkDiagonal(board):
        print(f"The winner is {winner}!")
        game_still_going = False
    elif checkDraw(board):
        game_still_going = False

# switch player turns
def switchPlayer():
    global current_player
    if current_player == "X":
        current_player = "O"
    else:
        current_player = "X"

#computer
def computer(board):
    while current_player == "O":
        position = random.randint(0,8)
        if board[position] == "_":
            board[position] = "O"
            switchPlayer()

#check for win or draw again
while game_still_going:
    printBoard(board)
    playerInput(board)
    checkWin()
    checkDraw(board)
    switchPlayer()
    computer(board)
    checkWin()
    checkDraw(board)