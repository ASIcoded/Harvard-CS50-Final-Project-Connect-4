from game import *
import random
# CITATION: https://stackoverflow.com/questions/6532881/how-to-make-a-copy-of-a-2d-array-in-python
from copy import deepcopy

# Simple algorithm to decide moves for easy mode
def simple_engine(player, opponent, board):
    # Play the winning move if there is one
    for column in range(COLUMNS):
        board_copy = deepcopy(board) 
        add_disc(player,column,board_copy)

        if check_for_win(player, board_copy):
            return column
        
    # Stop the opponent's winning move if there is one
    for column in range(COLUMNS):
        board_copy = deepcopy(board)
        add_disc(opponent,column,board_copy)

        if check_for_win(opponent, board_copy):
            return column

    # Play a random move 
    else:
        column = random.randint(0, COLUMNS-1)
        while not add_disc(player, column, board_copy):
            column = random.randint(0, COLUMNS-1)
    
        return column
    

# Scores for evaluation on the connect 4 grid based on discs position close to the center
# CITATION: https://www.youtube.com/watch?v=DV5d31z1xTI
scores = [
    [3, 4, 5, 7, 5, 4, 3],
    [4, 6, 8, 10, 8, 6, 4],
    [5, 7, 11, 13, 11, 7, 5],
    [5, 7, 11, 13, 11, 7, 5],
    [4, 6, 8, 10, 8, 6, 4],
    [3, 4, 5, 7, 5, 4, 3]
]


# Calculate the score for a given sequence of 4 based on how many player's discs there are
def score_sequence_of_four(player, sequence):
    score = 0

    # Wins game
    if sequence.count(player) == 4:
        score += 1000
    
    # 3 in a row
    if sequence.count(player) == 3 and sequence.count(0) == 1:
        score += 25
    
    # 2 in a row
    if sequence.count(player) == 2 and sequence.count(0) == 2:
        score += 10
    
    return score


# Calculate the evaluation for all the possible sequences of 4 on the board for a player
def calculate_score(player, board):
    score = 0

    # Scores based on disc's position on the board
    for row in range(ROWS):
        for column in range(COLUMNS):
            if board[row][column] == player:
                score += scores[row][column]
    
    # Score for rows
    for row in board:
        for column in range(COLUMNS-3):
            sequence = [row[column], row[column+1], row[column+2], row[column+3]]
            score += score_sequence_of_four(player, sequence)
    
    # Score for columns
    for column in range(COLUMNS):
        for row in range(ROWS-3):
            sequence = [board[row][column], board[row+1][column], board[row+2][column], board[row+3][column]]
            score += score_sequence_of_four(player, sequence)
    
    # Score for diagonals (\)
    for row in range(ROWS-3):
        for column in range(COLUMNS-3):
            sequence = [board[row][column], board[row+1][column+1], board[row+2][column+2], board[row+3][column+3]]
            score += score_sequence_of_four(player, sequence)
    
    # Score for diagonals (/)
    for row in range(3, ROWS):
        for column in range(COLUMNS-3):
            sequence = [board[row][column], board[row-1][column+1], board[row-2][column+2], board[row-3][column+3]]
            score += score_sequence_of_four(player, sequence)

    return score


# Evaluate a given connect 4 board by calculating the difference between the two player's scores
def evaluate_position(engine, player, board): 
    engine_score = calculate_score(engine, board)
    player_score = calculate_score(player, board)

    return engine_score - player_score

# Order of columns to check (as middle is likely to be highest points)
column_index = [3,4,2,5,1,6,0]

# Minimax algorithm to decide moves for challenge mode
# CITATION: https://www.youtube.com/watch?v=l-hh51ncgDI
# CITATION: Had to use ChatGPT for parts of the minimax algorithm
def minimax_engine(depth, board, engine, player, maximising_player, alpha, beta):
    # Base case: Game over in current position or max depth reached
    if depth == 0 or check_for_draw(board) or check_for_win(engine, board) or check_for_win(player, board):
        evaluation = evaluate_position(engine, player, board)
        return evaluation, -1
    
    # Engine move
    if maximising_player:
        # Initialise max evaluation and best column
        max_evaluation = -1000
        best_column = -1

        # Iterate through each possible board position
        for column in column_index:
            board_copy = deepcopy(board)

            if add_disc(engine, column, board_copy):
                # Recursively call the function with depth-1 and for the player's turn
                evaluation, temp = minimax_engine(depth-1, board_copy, engine, player, False, alpha, beta)

                # Update max evaluation and best column
                if evaluation > max_evaluation:
                    max_evaluation = evaluation
                    best_column = column

                # Alpha beta pruning
                alpha = max(alpha, evaluation)
                if beta <= alpha:
                    break
        
        return max_evaluation, best_column

    # Player move
    else:
        # Initialise min evaluation and best column
        min_evaluation = 1000
        best_column = -1

        # Iterate through each possible board position
        for column in column_index: 

            board_copy = deepcopy(board)

            if add_disc(player, column, board_copy):
                # Recursively call the function with depth-1 and for the engine's turn
                evaluation, temp = minimax_engine(depth-1, board_copy, engine, player, True, alpha, beta)

                # Update min evaluation and best column
                if evaluation < min_evaluation:
                    min_evaluation = evaluation
                    best_column = column
                
                # Alpha beta pruning
                beta = min(beta, evaluation)
                if beta <= alpha:
                    break
        
        return min_evaluation, best_column
