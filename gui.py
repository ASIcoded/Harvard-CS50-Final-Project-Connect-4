from game_settings import *

# Create game screen
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Connect 4")

# List to store the positions of the discs
discs = []
# List to store which player played that disc
players = []


# Draw the connect 4 board
def draw_board():
    for row in range(ROWS):
        for column in range(COLUMNS):
            # Components of each rectangle drawn to the screen
            # CITATION: https://www.pygame.org/docs/ref/rect.html
            x_position = column * TILE_SIZE
            y_position = row * TILE_SIZE
            width = TILE_SIZE
            height = TILE_SIZE
            
            # Draw each rectangle to the screen
            # CITATION: https://www.pygame.org/docs/ref/draw.html#pygame.draw.rect
            rectangle = pygame.draw.rect(screen, BLUE, (x_position, y_position, width, height))

            # Placeholder white circle to store disc at the centre of each rectangle
            # CITATION: https://www.pygame.org/docs/ref/draw.html#pygame.draw.circle
            pygame.draw.circle(screen, WHITE, (rectangle.center), CIRCLE_RADIUS)
    

# Draw each disc that has been added to the board
def draw_disc():
    for coordinates in discs:
        # Find out which player played that disc
        # CITATION: https://www.programiz.com/python-programming/methods/list/index
        player = players[discs.index(coordinates)]

        # Draw the disc with a different colour depending on the player
        if player == 1:
            pygame.draw.circle(screen, RED, coordinates, CIRCLE_RADIUS)
        
        if player == 2:
            pygame.draw.circle(screen, YELLOW, coordinates, CIRCLE_RADIUS)


# Find out which column to add the disc based on the mouse position
def find_column():
    mouse_position = pygame.mouse.get_pos() 
    x_coordinate = mouse_position[0]

    column = x_coordinate // TILE_SIZE
    return column


# Find out what row to add the disc to for each column
def find_row(column, board):
    for i in range(ROWS):
        row = ROWS - 1 - i
        if board[row][column] == 0:
            return row


# Add the coordinates of the disc to discs and the player that played it to players
def update_discs(row, column, player):
    # Find the coordinates of the disc
    rectangle_position = pygame.Rect((column * TILE_SIZE, row * TILE_SIZE, TILE_SIZE, TILE_SIZE))
    coordinates = rectangle_position.center

    # Add the coordinates of the disc to the discs list
    discs.append(coordinates)

    # Add the player who played that disc to the players list
    players.append(player)
