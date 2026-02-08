import pygame
import sys


# Initialize pygame
pygame.init()

# Set up the window (width, height)
screen = pygame.display.set_mode((800, 600))

# Set window title
pygame.display.set_caption("My First Pygame Window")

# Main loop
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Fill the screen with a color (RGB)
    screen.fill((30, 30, 30))

    # Update the display
    pygame.display.update()

# Quit pygame
pygame.quit()
sys.exit()
