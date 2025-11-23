import pygame

pygame.init()

screen_height, screen_width = 500, 500
screen = pygame.display.set_mode((screen_height, screen_width))
pygame.display.set_caption("My first game screen")
screen.fill("grey")

image = pygame.transform.scale(
pygame.image.load("download (2).jpg").convert(),
(300, 300)   
)

done = False

while not done:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True

    screen.blit(image, (100, 100))
    pygame.display.update()

pygame.quit()
    

    


