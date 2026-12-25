from gui import *
from game import *
from engine import *

# Main menu screen displayed before the game begins
def main_menu():
    global two_player_mode

    # Main menu title
    # CITATION: https://stackoverflow.com/questions/20842801/how-to-display-text-in-pygame
    connect_4_text = FONT.render("Connect 4!", True, BLACK, BLUE)
    connect_4_text_rect = connect_4_text.get_rect()
    connect_4_text_rect.center = (350,100)

    # One player button
    one_player_text = FONT.render("One Player", True, BLACK, RED)
    one_player_text_rect = one_player_text.get_rect()
    one_player_text_rect.center = (350,250)
    
    # Two player button
    two_player_text = FONT.render("Two Player", True, BLACK, YELLOW)
    two_player_text_rect = two_player_text.get_rect()
    two_player_text_rect.center = (350,400)
    
    while True:
        # Background colour
        screen.fill(BLUE)

        # Show the title and buttons on the screen
        screen.blit(connect_4_text, connect_4_text_rect) 
        screen.blit(one_player_text, one_player_text_rect)
        screen.blit(two_player_text, two_player_text_rect)

        # Get current mouse position
        # CITATION: https://www.pygame.org/docs/ref/mouse.html#pygame.mouse.get_pos
        mouse_position = pygame.mouse.get_pos()
            
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()

            if event.type == pygame.MOUSEBUTTONDOWN:
                # One player button clicked
                # CITATION: https://www.pygame.org/docs/ref/rect.html#pygame.Rect.collidepoint
                if one_player_text_rect.collidepoint(mouse_position):
                    two_player_mode = False
                    select_difficulty_screen() # Redirect to select difficulty screen
                    
                # Two player button clicked
                elif two_player_text_rect.collidepoint(mouse_position):
                    two_player_mode = True
                    play_game() # Start the game
        
        pygame.display.flip()


# Screen to select difficulty for one player mode
def select_difficulty_screen():
    global easy_mode

    # Main menu heading
    connect_4_text = FONT.render("Connect 4!", True, BLACK, BLUE)
    connect_4_text_rect = connect_4_text.get_rect()
    connect_4_text_rect.center = (350,100)

    # Easy mode button
    easy_text = FONT.render("Easy", True, BLACK, RED)
    easy_text_rect = easy_text.get_rect()
    easy_text_rect.center = (350,250)

    # Challenge mode button
    challenge_text = FONT.render("Challenge", True, BLACK, YELLOW)
    challenge_text_rect = challenge_text.get_rect()
    challenge_text_rect.center = (350,400)
    
    while True:
        # Background colour
        screen.fill(BLUE)

        # Show the title and buttons on the screen
        screen.blit(connect_4_text, connect_4_text_rect) 
        screen.blit(easy_text, easy_text_rect)
        screen.blit(challenge_text, challenge_text_rect)

        # Get current mouse position
        mouse_position = pygame.mouse.get_pos()
            
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()

            if event.type == pygame.MOUSEBUTTONDOWN:
                # Easy mode clicked
                if easy_text_rect.collidepoint(mouse_position):
                    easy_mode = True
                    play_game()
                    
                # Challenge mode clicked
                elif challenge_text_rect.collidepoint(mouse_position):
                    easy_mode = False
                    play_game()
        
        pygame.display.flip()


# The function called to actually play the game
def play_game():
    # Create the connect 4 board:
    connect_4_board = create_board()

    # Empty the board at the start of the game
    discs.clear()
    players.clear()

    # Create the two players
    player_1 = 1
    player_2 = 2

    # Initialise the player to player_1
    current_player = player_1

    if two_player_mode:
        # Player vs Player game
        two_player_game_loop(player_1, player_2, current_player,  connect_4_board)
    
    else:
        # Player vs Computer game
        one_player_game_loop(player_1, player_2, current_player, connect_4_board)


# Game loop for one player mode
def one_player_game_loop(player_1, player_2, current_player, board):
    run = True
    while run:
        # Keep track of when a disc has been added to the board
        move_made = False

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False

            # Player 1 (human) makes a move
            if event.type == pygame.MOUSEBUTTONDOWN and current_player == player_1:
                    # Find the row and column on the board to place disc
                    column = find_column()
                    row = find_row(column, board) 

                    # Update the board with the discs for human move
                    if add_disc(current_player, column, board):
                        update_discs(row,column,current_player)
                        move_made = True

        # Player 2 (engine) makes a move
        if current_player == player_2:
            # Prevent user adding discs while engine making move
            # CITATION: https://www.pygame.org/docs/ref/event.html#pygame.event.set_blocked
            pygame.event.set_blocked(pygame.MOUSEBUTTONDOWN)

            # Easy mode move
            if easy_mode == True:
                column = simple_engine(player_2, player_1, board)
            
            # Challenge mode move
            else:
                evaluation, column = minimax_engine(6, board, player_2, player_1, True, -1000, 1000)
        
            row = find_row(column, board)

            # Update the board with the discs for computer move
            if add_disc(current_player, column, board):
                update_discs(row,column,current_player)
                move_made = True
                
                # User can add discs again
                # CITATION: https://www.pygame.org/docs/ref/event.html#pygame.event.set_allowed
                pygame.event.set_allowed(pygame.MOUSEBUTTONDOWN)

                # CITATION: https://www.pygame.org/docs/ref/event.html#pygame.event.clear
                pygame.event.clear(pygame.MOUSEBUTTONDOWN)

        # Update the board on the screen
        draw_board()    
        draw_disc()

        # Check if the game has ended
        check_if_game_over(current_player, board)

        # Switch to next player's turn once a disc has been added by the current player 
        if move_made:
            if current_player == player_1:
                current_player = player_2
            
            else:
                current_player = player_1
    
        pygame.display.flip()

    pygame.quit()


# Game loop for two player mode
def two_player_game_loop(player_1, player_2, current_player, board):
    run = True
    while run:
        # Keep track of when a disc has been added to the board
        move_made = False

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False
            
            if event.type == pygame.MOUSEBUTTONDOWN:
                    # Find the row and column on the board to place disc
                    column = find_column()
                    row = find_row(column, board)

                    # Update the board with the discs
                    if add_disc(current_player, column, board):
                        update_discs(row, column, current_player)
                        move_made = True
            
        # Update the board on the screen
        draw_board()    
        draw_disc()

        # Check if the game has ended
        check_if_game_over(current_player, board)
    
        # Switch to next player's turn
        if move_made:
            if current_player == player_1:
                current_player = player_2
            
            else:
                current_player = player_1
    
        pygame.display.flip()

    pygame.quit()


# Checks if the game is over and displays the necessary game over screen
def check_if_game_over(current_player, board):     
    if check_for_win(current_player, board):
        # Winner text for engine in one player game
        if current_player == 2 and two_player_mode == False:
            winner = "Engine wins!"
        
        # Winner text for human in one player game
        elif current_player == 1 and two_player_mode == False:
            winner = "You win!"
        
        # Winner text for two player game
        else:
            winner = f"Player: {current_player} wins!"
        
        # Game over screen text
        game_over_text = FONT.render("Game Over",True,BLACK)
        winner_text = FONT.render(winner,True, BLACK )   

        # Display game over screen
        game_over_screen(game_over_text, winner_text)             
    
    elif check_for_draw(board):  
        # Draw text
        game_over_text = FONT.render("Game Over",True,BLACK)
        winner_text = FONT.render("It's a draw!",True, BLACK )

        # Display game over screen
        game_over_screen(game_over_text, winner_text)


# Screen displayed once the game is over
def game_over_screen(game_over_text, winner_text):
    # Game over screen buttons
    play_again_text = FONT.render("Play again", True, BLACK, GREEN)
    play_again_text_rect = play_again_text.get_rect()
    play_again_text_rect.center = (350,300)

    quit_text = FONT.render("Quit", True, BLACK, GREEN)
    quit_text_rect = quit_text.get_rect()
    quit_text_rect.center = (350,400)

    while True:
        # Show text and buttons on screen
        screen.blit(game_over_text, (200, 50))
        screen.blit(winner_text,(200,150))
        screen.blit(quit_text, quit_text_rect)
        screen.blit(play_again_text, play_again_text_rect)

        # Get current mouse position
        mouse_position = pygame.mouse.get_pos()
            
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()

            if event.type == pygame.MOUSEBUTTONDOWN:
                # Quit button
                if quit_text_rect.collidepoint(mouse_position):
                    pygame.quit()
                    exit()
                    
                # Play again button
                elif play_again_text_rect.collidepoint(mouse_position):
                    main_menu()
        
        pygame.display.flip()
        