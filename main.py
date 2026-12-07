
#Initialize Pygame
           
import pygame

pygame.init()

#Set up the game window

screen = pygame.display.set_mode((1200, 800))
grass_img = pygame.image.load('Grass.png').convert_alpha()
grass_img = pygame.transform.scale(grass_img, (50,50))

pygame.display.set_caption("Petal Pals")

def grass(grass_img):
    grass_width, grass_height = grass_img.get_size()
    spacing_x = 80
    spacing_y = 50

    for row in range(0, 800, spacing_y):

        # Shift every other row sideways
        if (row // spacing_y) % 2 == 0:
            offset = 0
        else:
            offset = spacing_x // 2

        for x in range(-grass_width, 1200, spacing_x):
            screen.blit(grass_img, (x + offset, row))

#Game loop

running = True

while running:

    screen.fill((0, 128, 0))

    grass(grass_img)
    

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    

    pygame.display.flip()

#Quit Pygame
pygame.quit()

