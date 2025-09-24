#//* I added explanatory comments (in green) to the code to make it easier to understand for you my followers hehehe //*

import tkinter #tk-interface module to create graphical user interface librarys

def set_title(row, column):
    global current_player

    if (game_over): #if the game is over, do nothing
        return

    if board[row][column]["text"] != "":
        return

    board[row][column]["text"] = current_player #set the button text to the current player's symbol (X or O)

    if current_player == player2: #it switches our current player after each turn
        current_player = player1
    else:
        current_player = player2

    label["text"] = current_player+"'s turn" #update the label to show the current player's turn

#general win conditions
    check_winner()

def check_winner():
    global turns, game_over
    turns += 1

    # win conditions: 3 box in a row horizontally only
    for row in range(3):
        if (board[row][0]["text"] == board[row][1]["text"] == board[row][2]["text"] and board[row][0]["text"] != ""):
            label.config(text=board[row][0]["text"] + " We got a winner!", foreground=color_yellow)
            for column in range(3):
                board[row][column].config(background=color_lightgray, foreground=color_yellow)
            game_over = True
            return
    # win conditions: 3 box in a row vertically only
    for column in range(3):
        if (board[0][column]["text"] == board[1][column]["text"] == board[2][column]["text"] and board[0][column]["text"] != ""):
            label.config(text=board[0][column]["text"] + " We got a winner!", foreground=color_yellow)
            for row in range(3):
                board[row][column].config(background=color_lightgray, foreground=color_yellow)
            game_over = True
            return
    # win conditions: 3 box in a row diagonally only
    if (board[0][0]["text"] == board[1][1]["text"] == board[2][2]["text"] and board[0][0]["text"] != ""):
        label.config(text=board[0][0]["text"] + " We got a winner!", foreground=color_yellow)
        for i in range(3):
            board[i][i].config(background=color_lightgray, foreground=color_yellow)
        game_over = True
        return
    
#in a draw situation
    if (turns == 9):
        game_over = True
        label.config(text="It's a draw!", foreground=color_red)
        
def restart_game():
    global turns, game_over
    turns = 0
    game_over = False

    label.config(text=current_player+"'s turn", foreground="black")

    for row in range(3):
        for column in range(3):
            board[row][column].config(text="", background=color_green, foreground=color_blue)


#game board setup
board = [[0, 0, 0], 
         [0, 0, 0], 
         [0, 0, 0]]
player1 = "X"
player2 = "O"
current_player = player1

color_red = "red"
color_blue = "blue"
color_green = "green"
color_yellow = "yellow"
color_lightgray = "lightgray"

turns = 0
game_over = False


#window setup
window = tkinter.Tk() #create the game plate
window.title("War cross game by Domi") #title of the game
window.resizable(False, False) #make the game plate non-resizable

frame = tkinter.Frame(window) #create a frame inside the game plate
label = tkinter.Label(frame, text=current_player+"'s turn", font=("Comic sans MS", 24), background=color_lightgray, foreground="black") #create a label inside the frame
label.grid(row=0, column=0, columnspan=3, sticky="we") #pack the label
frame.pack() 

for row in range(3): #create a 3x3 grid of box
    for column in range(3):
        board[row][column] = tkinter.Button(frame, text="", font=("Consolas", 50,"bold"), background="black", foreground=color_blue,width=5, height=1, 
                                        command=lambda row=row, column=column: set_title(row, column)) #create a button inside each box
        board[row][column].grid(row=row+1, column=column)

button_restart = tkinter.Button(frame, text="Restart", font=("Comic sans MS", 22), background=color_lightgray, foreground="black", command=restart_game)#create a restart button
button_restart.grid(row=4, column=0, columnspan=3, sticky="we") #grid the restart button

#center your window on the screen
window.update() #update the game plate
window_width = window.winfo_width() #get the width of the game plate
window_height = window.winfo_height() #get the height of the game plate
screen_width = window.winfo_screenwidth() #get the width of the screen
screen_height = window.winfo_screenheight() #get the height of the screen
window_x = int ((screen_width/2) - (window_width/2))
window_y = int((screen_height/2)-(window_height/2)) #calculate

#so we basically center the game plate on the screen by doing "w x h + x + y"
window.geometry(f"{window_width}x{window_height}+{window_x}+{window_y}")
window.mainloop() #run the game plate 