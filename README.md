# Connect 4!

#### Video Demo: <https://youtu.be/8dL4YOtGWd0>

## Project Inspiration:
Connect 4 is a game I often play with my family and so I knew it would be a fun game to make and play. Initially I was planning on making a simple connect 4 game for two players to play, however, after watching [Harvard CS50's video on AI](https://cs50.harvard.edu/x/weeks/ai/), specifically the section on the minimax algorithm with tic tac toe, I was inspired to attempt an implementation of the minimax algorithm for the connect 4 game.

I decided to make the game with python using the pygame library for the GUI as I already have a fair amount of experience with python and some experience using pygame.

## Aim of the game:
Connect 4 is a board game where two players take turns to place a disc on the board with the aim of placing 4 of their discs in a row (horizontally, vertically or diagonally). Play with your friends or take on the computer at this fun game. The choice is yours!

## Project features:
### Main menu screen
- Connect 4 title
- One player mode option
- Two player mode option

![Main menu screen screenshot](images/main_menu_screen.png)

### One player mode (Player vs Computer)
- Select difficulty screen
    - Easy mode option
    - Challenge mode option
    - ![Select difficulty screen screenshot](images/select_difficulty_screen.png)
- Easy mode
    - Simple algorithm to (mostly) randomly decide next move
- Challenge mode
    - Minimax algorithm to decide next move

### Two player mode (Player vs Player)
- Play against a friend!

### Game over Screen
- Display winner
- Play again option
- Quit game option
- ![Game over screen screenshot](images/game_over_screen.png)

## Project implementation

### `main.py`
This file calls the `main_menu()` function which starts and the game and is the file you run to actually play the game.

### `game_settings.py`
This file contains the main global variables/constants used by the game including:
- Defining `ROWS` and `COLUMNS` for the connect 4 board
- Size of screen, board and tiles
- Colours and fonts to be used
- Boolean variables `two_player_mode` to determine one player or two player as well as `easy_mode` to determine easy or challenge mode

Having these variables in a separate file was easier as all the other files could just import the game settings and they didn't have to be redefined each time.

### `game.py`
This file contains the functions required to actually play a game of connect 4. This involves creating the initial empty board, the ability to add discs to the board as well as check for a winner or a draw.

- `create_board()`
Creates a 2D array of size 6 rows x 7 columns where all the values are initialised to 0. The number 0 was used to represent an empty position on the board.

- `add_disc(disc, column, board)`
Adds the disc to the lowest available row in the desired column. This will update the 2D array at that position by repalcing the 0 with either 1 (for player 1) or 2 (for player 2)

- `validate_add_disc(column, board)`
Helper function used by `add_disc(disc, column, board)` to check that the column provided is allowed and also to check if the column has already been filled to the top.

- `check_for_win(player,board)`
Iterates through all the possible ways to make 4 in a row horizontally, vertically and diagonally to check if the given player has won. 

- `check_for_draw(board)`
Iterates through the board and if it finds a 0 then it isn't a draw as an empty square remains. If it reaches the end of the board and all of positions are filled (No 0's in the 2D array) then it's a draw.

### `engine.py`
This file contains all the functions and components required for the simple random engine (easy mode) as well as the minmax engine (challenge mode)

- `simple_engine(player, opponent, board)` 
This if the function used during easy mode for the computer to generate moves
    - Create a copy of the current board state
    - Try to add a disc to each column as itself and check if any of those is a winning move, if so, pick that move
    - Otherwise, try to add a disc to each column as the opponent and check if the opponent has a winning move, if so, pick that move to block the opponent
    - If none of the above is true, pick a random column to place the disc

- `score_sequence_of_four(player, sequence)`
Given a possible sequence of connect 4 on the board, it return a score based on the number of discs in a row

- `calculate_score(player, board)`
Iterates through all the possible sequences of 4 and adds up the scores for all of them

- `evaluate_position(engine, player, board)`
Calculates the score for both the player and engine and then returns the final evaluation to be used by the minimax engine

- `minimax_engine(depth, board, engine, player, maximising_player, alpha, beta)`
This is the function used during challenge mode for the computer to generate moves
    - Uses the minimax algorithm to decide best moves. Engine is the maximising player, human is the minimising player
    - Given a current board it recursively creates a tree of possible boards up to a certain depth
    - Uses alpha beta pruning to remove some branches on the tree.

### `gui.py`
This file contains the functions and components required to display the connect 4 board on the screen and allow users to click and interact with it

- `draw_board()`
    - Function used to display the connect 4 board on the screen. 
    - Iterates through the rows and columns and for each position draws a blue rectangle
    - At the centre of each rectangle draws a white circle to make it look like an empty position to place a tile

- `draw_disc()`
    - Function used to display the red and yellow discs added by the player(s) and/or computer. 
    - During the game, the `discs` list will store coordinates representing where on the board the discs should go.
    - Alongside it, the `players` list will store which player played each disc.
    - For example `discs = [(x1, y1), (x2, y2) ...]` and `players = [1, 2 ...]`
    - Then, depending on the player, either a yellow circle or red circle will be drawn at the position which will replace the white circle drawn at that position before.

- `find_column()`
    - Function to identify which column to add the disc based on where the user has clicked
    - Gets the current x position of the mouse and then integer division by size of a column to find the column

- `find_row(column, board)`
    - Function that finds the lowest available row on the board for a given column

- `update_discs(row, column, player)`
    - Function that identifies the coordinates to place a disc given the row and column
    - It then adds that coordinate to the `discs` list
    - And then it adds the player to the `players` list

### `game_loops.py`
- Diagram showing the order of the different game screens and game loops ![Game loops order diagram](images/game_loops_diagram.png)

- `main_menu()`
    - First screen displayed when game starts with connect 4 title, one player and two player options
    - One player: Updates the variable `two_player_mode = False` and calls `select_difficulty_screen()`
    - Two player: Updates the variable `two_player_mode = True` and calls `play_game()`

- `select_difficulty_screen()`
    - Screen after one player mode selected with connect 4 title, easy mode and challenge mode
    - Easy mode: Updates the variable `easy_mode = True` and calls `play_game()`
    - Challenge mode: Updates the variable `easy_mode = False` and calls `play_game()`

- `play_game()`
    - Creates the connect 4 board by calling `create_board()`
    - Clears the `discs` and `players` lists so they are empty for the start of the game
    - Initialises player 1 and player 2 as well as the current player variables for the game loops
    - Calls either `one_player_game_loop(player_1, player_2, current_player, connect_4_board)` or `two_player_game_loop(player_1, player_2, current_player,  connect_4_board)` depending on the `two_player_mode` variable

- `one_player_game_loop(player_1, player_2, current_player, connect_4_board)`
    - Function for players vs computer game
    - Alternates between player click on board and computer selecting move based on difficulty

- `two_player_game_loop(player_1, player_2, current_player, board)`
    - Function for handling the player vs player game

- `check_if_game_over(current_player, board)`
    - Function used by the game loops that checks for a draw or checks for a win and then displays the required game over screen if required

- `game_over_screen(game_over_text, winner_text)`
    - Once the game is over this screen is displayed with the winner (or draw) text, a play again option and a quit option

## References

### Pygame
https://www.pygame.org/docs/ref/font.html#pygame.font.SysFont
Fonts in pygame - used for text in the menu screens and game over screen.

https://www.pygame.org/docs/ref/rect.html
Rect object in pygame - used for the connect 4 board GUI.

https://www.pygame.org/docs/ref/draw.html#pygame.draw.rect
Drawing Rect objects in pygame - used to draw the connect 4 board.

https://www.pygame.org/docs/ref/draw.html#pygame.draw.circle
Drawing circles in pygame - used to draw the discs on the connect 4 board.

https://www.pygame.org/docs/ref/mouse.html#pygame.mouse.get_pos
Finding mouse position in pygame: Used to get the coordinates of the mouse potition of where the user clicked when finding out where to add the disc or option buttons being clicked

https://www.pygame.org/docs/ref/rect.html#pygame.Rect.collidepoint
Rect objects collision point in pygame - Used to check if the mouse clicked on a rectangle (button) for the menu screens and game over screen.

https://stackoverflow.com/questions/20842801/how-to-display-text-in-pygame
How to display text in pygame - Used to understand how to show the text for menu screens and game over screen.

### Minimax
https://cs50.harvard.edu/x/weeks/ai/
Harvard CS50 AI - General introduction to minimax algorithm 

https://www.youtube.com/watch?v=l-hh51ncgDI
Algorithms Explained, minimax and alpha-beta pruning - More detailed explanation of minimax with alpha beta pruning

https://www.youtube.com/watch?v=DV5d31z1xTI
Simple Explanation of the Minimax Algorithm with Alpha-Beta Pruning with Connect 4 - Got the idea to assign scores based on the discs position on the board as well as more understanding of minimax with alpha beta pruning for connect 4

ChatGPT: For understanding the minimax algorithm, alpha beta pruning as well as help with parts of the implementation and debugging of the minimax engine.

### Other
https://www.programiz.com/python-programming/methods/list/index
How to find the index of an element in a list - used by the players list and discs list as the player index corresponds to the discs index

https://www.w3schools.com/python/python_variables_global.asp
Changing the value of a global variable in a function - used for the game settings easy mode and two player mode

https://www.geeksforgeeks.org/python/different-ways-to-clear-a-list-in-python/
How to clear a list in python - used to clear the discs and players lists at the start of each game
#   C o n n e c t - 4  
 