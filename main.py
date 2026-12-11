
#Initialize Pygame
           
import pygame

pygame.init()

#Set up the game window

seedlings = {}

cam_y = 0 
cam_x = 0 
world_x = 0 
world_y = 0
seedling_x = 0
seedling_y = 0 
collision = False 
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

def seedling(seedlings, cam_x, cam_y, world_x, world_y):

    for x, y in list(seedlings.keys()):

        seedling_x = x - cam_x - (seedling_img.get_width()//2)
        seedling_y = y - cam_y - (seedling_img.get_width()-20)

        seedling_rect = pygame.Rect(
            seedling_x - 20,
            seedling_y,
            seedling_img.get_width() + 40,
            seedling_img.get_height() + 20
        )

        collision = False

        for other_position, existing_rect in seedlings.items():

            if other_position != (x, y) and isinstance(existing_rect, pygame.Rect):

                if seedling_rect.colliderect(existing_rect):
                    collision = True
                    break

        if collision:
            seedlings[(x, y)] = 0
            return True

        seedlings[(world_x, world_y)] = seedling_rect

        pygame.draw.rect(screen, (255, 0, 0), seedling_rect, 2)

        screen.blit(seedling_img, (seedling_x, seedling_y))

    return False



#Game loop

running = True

while running:

    screen.fill((0, 128, 0))

    grass(grass_img,cam_x, cam_y)

    cam_x, cam_y = camera(cam_x, cam_y)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        
        if event.type == pygame.MOUSEBUTTONDOWN:
            mouse_x, mouse_y = pygame.mouse.get_pos()
            world_x = mouse_x + cam_x
            world_y = mouse_y + cam_y

            seedlings[(world_x, world_y)] = 0
            

    collision = seedling(seedlings, cam_x, cam_y, world_x, world_y)
    print(seedlings)
    print(collision)


    pygame.display.flip()

#Quit Pygame
pygame.quit()






