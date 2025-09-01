# this allows us to use code from
# the open-source pygame library
# throughout this file
import pygame
from constants import *

def main():
    pygame.init()
    print("Starting Asteroids!")
    print("Screen width: 1280")
    print("Screen height: 720")
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    game_loop(screen)  # Pass screen to the game loop

def game_loop(screen):
    running = True
    while running:
        # Step 1: Handle user input
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        # Step 2: Update game world (we'll add this later)

        # Step 3: Draw to screen
        screen.fill((0, 0, 0))  # Fill screen with black
        pygame.display.flip()  # Refresh screen

if __name__ == "__main__":
    main()
