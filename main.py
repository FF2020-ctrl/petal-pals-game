
#Initialize Pygame
           
import pygame

pygame.init()

#Set up the game window

seedlings = []

cam_y = 0 
cam_x = 0 
world_x = 0 
world_y = 0 
screen = pygame.display.set_mode((1200, 800))
grass_img = pygame.image.load('Grass.png').convert_alpha()
grass_img = pygame.transform.scale(grass_img, (50,50))
seedling_img = pygame.image.load("Seedling.png").convert_alpha()
seedling_img = pygame.transform.scale(seedling_img, (100,100))

pygame.display.set_caption("Petal Pals")

def grass(grass_img, cam_x, cam_y):

    grass_width, grass_height = grass_img.get_size()
    spacing_x = 80
    spacing_y = 50

    start_x = (cam_x // spacing_x) * spacing_x - spacing_x
    start_y = (cam_y // spacing_y) * spacing_y - spacing_y

    for row in range(start_y, cam_y + 800 + spacing_y, spacing_y):

        # Shift every other row sideways
        if (row // spacing_y) % 2 == 0:
            offset = 0
        else:
            offset = spacing_x // 2

        for x in range(start_x, cam_x + 1200 + spacing_x, spacing_x):
            screen.blit(
                grass_img,
                (x + offset - cam_x, row - cam_y)
            )

def camera(cam_x, cam_y):
    keys = pygame.key.get_pressed()

    if keys[pygame.K_RIGHT]:
        cam_x += 7

    if keys[pygame.K_LEFT]:
        cam_x -= 7

    if keys[pygame.K_UP]:
        cam_y -= 7

    if keys[pygame.K_DOWN]:
        cam_y += 7

    cam_x = max(-430, min(cam_x, 430))
    cam_y = max(-340, min(cam_y, 340))

    return cam_x, cam_y
        

#Game loop

running = True

while running:

    screen.fill((0, 128, 0))

    grass(grass_img,cam_x, cam_y)
    

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        
        if event.type == pygame.MOUSEBUTTONDOWN:
            mouse_x, mouse_y = pygame.mouse.get_pos()
            world_x = mouse_x + cam_x
            world_y = mouse_y + cam_y

            seedlings.append((world_x, world_y))
            


    cam_x, cam_y = camera(cam_x, cam_y)

    for x, y in seedlings:
        screen.blit(seedling_img, (
            x - cam_x - (seedling_img.get_width()//2),
            y - cam_y - (seedling_img.get_width()-20)
        ))
        
    
        

    pygame.display.flip()

#Quit Pygame
pygame.quit()



