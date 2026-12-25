from game_settings import *

# Create the empty connect 4 board with all values set to 0
def create_board():
    board = []
    for i in range(ROWS):
        temp = []
        for j in range(COLUMNS):
            temp.append(0)
        board.append(temp)
    
    return board


# Add a disc to the lowest available row for a column
def add_disc(disc, column, board):
    # Check if the disc is allowed to be added to that column
    if not validate_add_disc(column, board):
        return False
    
    # Find lowest available row in the column and add the disc to it
    for i in range(ROWS):
        row = ROWS - 1 - i
        if board[row][column] == 0:
            board[row][column] = disc
            return True
    
    return False


# Validate a disc being added to a column
def validate_add_disc(column, board):
    # Check if a column in the valid range
    if column < 0 or column > COLUMNS-1:
        return False
    
    # Check if the column is already full
    if board[0][column] != 0:
        return False
    
    return True


# Check if a player has won the game
def check_for_win(player,board):
    # Check for 4 in a row horizontally
    for row in board:
        for column in range(COLUMNS-3):
            if row[column] == row[column+1] == row[column+2] == row[column+3] == player:
                return True
    
    # Check for 4 in a row vertically
    for column in range(COLUMNS):
        for row in range(ROWS-3):
            if board[row][column] == board[row+1][column] == board[row+2][column] == board[row+3][column] == player:
                return True
    
    # Check for 4 in a row diagonally left upwards (\)
    for row in range(ROWS-3):
        for column in range(COLUMNS-3):
            if board[row][column] == board[row+1][column+1] == board[row+2][column+2] == board[row+3][column+3] == player:
                return True
    
    # Check for 4 in a row diagonally right upwards (/)
    for row in range(3, ROWS):
        for column in range(COLUMNS-3):
            if board[row][column] == board[row-1][column+1] == board[row-2][column+2] == board[row-3][column+3] == player:
                return True 
            

# Check for a draw
def check_for_draw(board):
    # If there is an empty space on the connect 4 board it cannot be a draw
    for row in range(ROWS):
        for column in range(COLUMNS):
            if board[row][column] == 0:
                return False

    return True
