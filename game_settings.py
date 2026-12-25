import pygame

# Initialise pygame
pygame.init()

# Number of rows and columns for connect 4
ROWS = 6
COLUMNS = 7

# Size of each tile on connect 4 grid
TILE_SIZE = 100 

# Size of connect 4 discs
CIRCLE_RADIUS = TILE_SIZE / 2.5 

# Screen dimensions
WIDTH = COLUMNS * TILE_SIZE
HEIGHT = ROWS * TILE_SIZE

# Colours
BLUE = (0, 0, 255)
RED = (255, 0, 0)
YELLOW = (255, 255, 0)
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GREEN = (0, 255, 0)

# Font
# CITATION: https://www.pygame.org/docs/ref/font.html#pygame.font.SysFont
FONT = pygame.font.SysFont('Arial', 64, bold=True)

# Toggle between one player mode and two player mode
two_player_mode = False

# Toggle between easy mode and challenge mode
easy_mode = True
