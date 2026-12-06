
#Initialize Pygame

import pygame

pygame.init()

#Set up the game window

screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Petal Pals")

#Game loop

running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill((255, 240, 245))

    pygame.display.flip()

#Quit Pygame
pygame.quit()

