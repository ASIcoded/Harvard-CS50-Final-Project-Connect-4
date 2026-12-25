# Connect 4!

A Connect 4 game made with Python and Pygame. Play against a friend or take on the computer, which uses the minimax algorithm in challenge mode.

![Main menu screen](images/main_menu_screen.png)

## Contents

- [Project inspiration](#project-inspiration)
- [Aim of the game](#aim-of-the-game)
- [How to run](#how-to-run)
- [Project features](#project-features)
- [Project implementation](#project-implementation)
- [References](#references)

## Project inspiration

Connect 4 is a game I often play with my family, so I knew it would be a fun game to make and play. Initially, I was planning on making a simple Connect 4 game for two players. However, after watching [Harvard CS50's video on AI](https://cs50.harvard.edu/x/weeks/ai/), specifically the section on the minimax algorithm with tic-tac-toe, I was inspired to attempt an implementation of the minimax algorithm for Connect 4.

I decided to make the game with Python, using the Pygame library for the GUI, as I already have a fair amount of experience with Python and some experience using Pygame.

## Aim of the game

Connect 4 is a board game where two players take turns to place a disc on the board, with the aim of placing 4 of their discs in a row (horizontally, vertically or diagonally). Play with your friends or take on the computer at this fun game. The choice is yours!

## How to run

You will need Python 3 installed.

1. Clone or download this repository and open a terminal in the project folder.
2. Install Pygame:

   ```bash
   pip install pygame
   ```

3. Start the game:

   ```bash
   python main.py
   ```

## Project features

### Main menu screen

- Connect 4 title
- One player mode option
- Two player mode option

### One player mode (player vs computer)

- **Easy mode:** a simple algorithm that (mostly) randomly decides the next move
- **Challenge mode:** the minimax algorithm decides the next move

![Select difficulty screen](images/select_difficulty_screen.png)

### Two player mode (player vs player)

- Play against a friend!

### Game over screen

- Displays the winner (or a draw)
- Play again option
- Quit game option

![Game over screen](images/game_over_screen.png)

## Project implementation

### `main.py`

This file calls the `main_menu()` function, which starts the game. It is the file you run to actually play.

### `game_settings.py`

This file contains the main global variables and constants used by the game, including:

- `ROWS` and `COLUMNS` for the Connect 4 board
- Size of the screen, board and tiles
- Colours and fonts
- Boolean variables: `two_player_mode` to determine one or two player mode, and `easy_mode` to determine easy or challenge mode

Keeping these variables in a separate file was easier, as all the other files could just import the game settings instead of redefining them each time.

### `game.py`

This file contains the functions required to actually play a game of Connect 4. This involves creating the initial empty board, adding discs to the board and checking for a winner or a draw.

- `create_board()`
    - Creates a 2D array of 6 rows x 7 columns where all the values are initialised to 0
    - The number 0 represents an empty position on the board

- `add_disc(disc, column, board)`
    - Adds the disc to the lowest available row in the desired column
    - Updates the 2D array at that position by replacing the 0 with either 1 (for player 1) or 2 (for player 2)

- `validate_add_disc(column, board)`
    - Helper function used by `add_disc()` to check that the column provided is allowed and has not already been filled to the top

- `check_for_win(player, board)`
    - Iterates through all the possible ways to make 4 in a row horizontally, vertically and diagonally to check if the given player has won

- `check_for_draw(board)`
    - Iterates through the board and, if it finds a 0, then it isn't a draw as an empty position remains
    - If it reaches the end of the board and all of the positions are filled (no 0s in the 2D array), then it's a draw

### `engine.py`

This file contains all the functions required for the simple random engine (easy mode) as well as the minimax engine (challenge mode).

- `simple_engine(player, opponent, board)`
    - Function used during easy mode for the computer to generate moves
    - Creates a copy of the current board state
    - Tries adding its own disc to each column and, if any of those is a winning move, picks that move
    - Otherwise, tries adding the opponent's disc to each column and, if the opponent has a winning move, picks that move to block them
    - If neither of the above applies, picks a random column to place the disc

- `score_sequence_of_four(player, sequence)`
    - Given a possible sequence of 4 positions on the board, returns a score based on the number of discs in a row

- `calculate_score(player, board)`
    - Iterates through all the possible sequences of 4 and adds up their scores

- `evaluate_position(engine, player, board)`
    - Calculates the score for both the player and the engine, then returns the final evaluation to be used by the minimax engine

- `minimax_engine(depth, board, engine, player, maximising_player, alpha, beta)`
    - Function used during challenge mode for the computer to generate moves
    - Uses the minimax algorithm to decide the best move, where the engine is the maximising player and the human is the minimising player
    - Given the current board, recursively creates a tree of possible boards up to a certain depth
    - Uses alpha-beta pruning to remove some branches of the tree

### `gui.py`

This file contains the functions required to display the Connect 4 board on the screen and allow users to click and interact with it.

- `draw_board()`
    - Displays the Connect 4 board on the screen
    - Iterates through the rows and columns and draws a blue rectangle for each position
    - Draws a white circle at the centre of each rectangle to make it look like an empty position

- `draw_disc()`
    - Displays the red and yellow discs added by the player(s) and/or computer
    - During the game, the `discs` list stores coordinates representing where on the board the discs should go
    - Alongside it, the `players` list stores which player played each disc
    - For example, `discs = [(x1, y1), (x2, y2), ...]` and `players = [1, 2, ...]`
    - Depending on the player, either a yellow or red circle is drawn at the position, replacing the white circle drawn there before

- `find_column()`
    - Identifies which column to add the disc to based on where the user has clicked
    - Gets the current x position of the mouse and uses integer division by the size of a column to find the column

- `find_row(column, board)`
    - Finds the lowest available row on the board for a given column

- `update_discs(row, column, player)`
    - Identifies the coordinates to place a disc, given the row and column
    - Adds those coordinates to the `discs` list
    - Adds the player to the `players` list

### `game_loops.py`

This file contains the different game screens and game loops. The diagram below shows the order in which they run.

![Game loops order diagram](images/game_loops_diagram.png)

- `main_menu()`
    - First screen displayed when the game starts, with the Connect 4 title and the one player and two player options
    - One player: sets `two_player_mode = False` and calls `select_difficulty_screen()`
    - Two player: sets `two_player_mode = True` and calls `play_game()`

- `select_difficulty_screen()`
    - Screen displayed after one player mode is selected, with the Connect 4 title and the easy mode and challenge mode options
    - Easy mode: sets `easy_mode = True` and calls `play_game()`
    - Challenge mode: sets `easy_mode = False` and calls `play_game()`

- `play_game()`
    - Creates the Connect 4 board by calling `create_board()`
    - Clears the `discs` and `players` lists so they are empty for the start of the game
    - Initialises the player 1, player 2 and current player variables for the game loops
    - Calls either `one_player_game_loop()` or `two_player_game_loop()` depending on the `two_player_mode` variable

- `one_player_game_loop(player_1, player_2, current_player, connect_4_board)`
    - Handles the player vs computer game
    - Alternates between the player clicking on the board and the computer selecting a move based on the difficulty

- `two_player_game_loop(player_1, player_2, current_player, board)`
    - Handles the player vs player game

- `check_if_game_over(current_player, board)`
    - Used by the game loops to check for a win or a draw and display the game over screen if required

- `game_over_screen(game_over_text, winner_text)`
    - Displayed once the game is over, with the winner (or draw) text, a play again option and a quit option

## References

### Pygame

- [Fonts](https://www.pygame.org/docs/ref/font.html#pygame.font.SysFont) - used for text in the menu screens and game over screen
- [Rect objects](https://www.pygame.org/docs/ref/rect.html) - used for the Connect 4 board GUI
- [Drawing Rect objects](https://www.pygame.org/docs/ref/draw.html#pygame.draw.rect) - used to draw the Connect 4 board
- [Drawing circles](https://www.pygame.org/docs/ref/draw.html#pygame.draw.circle) - used to draw the discs on the Connect 4 board
- [Finding the mouse position](https://www.pygame.org/docs/ref/mouse.html#pygame.mouse.get_pos) - used to get the coordinates of where the user clicked, to find which column to add the disc to or which button was clicked
- [Rect collision with a point](https://www.pygame.org/docs/ref/rect.html#pygame.Rect.collidepoint) - used to check if the mouse clicked on a rectangle (button) in the menu screens and game over screen
- [How to display text in Pygame](https://stackoverflow.com/questions/20842801/how-to-display-text-in-pygame) - used to understand how to show the text for the menu screens and game over screen

### Minimax

- [Harvard CS50 AI](https://cs50.harvard.edu/x/weeks/ai/) - general introduction to the minimax algorithm
- [Algorithms Explained: minimax and alpha-beta pruning](https://www.youtube.com/watch?v=l-hh51ncgDI) - more detailed explanation of minimax with alpha-beta pruning
- [Simple Explanation of the Minimax Algorithm with Alpha-Beta Pruning with Connect 4](https://www.youtube.com/watch?v=DV5d31z1xTI) - gave me the idea to assign scores based on the discs' positions on the board, as well as a better understanding of minimax with alpha-beta pruning for Connect 4
- ChatGPT - used for understanding the minimax algorithm and alpha-beta pruning, as well as help with parts of the implementation and debugging of the minimax engine

### Other

- [Finding the index of an element in a list](https://www.programiz.com/python-programming/methods/list/index) - used with the `players` and `discs` lists, as the player index corresponds to the disc index
- [Changing the value of a global variable in a function](https://www.w3schools.com/python/python_variables_global.asp) - used for the easy mode and two player mode game settings
- [Clearing a list in Python](https://www.geeksforgeeks.org/python/different-ways-to-clear-a-list-in-python/) - used to clear the `discs` and `players` lists at the start of each game
