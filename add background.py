import pygame
pygame.init()


screen_width, screen_height = 600, 700
display = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("Six-Seven")


bg = pygame.transform.scale(
    pygame.image.load("oardefault.jpg").convert(),
    (screen_width, screen_height)
)

#
square = pygame.transform.scale(
    pygame.image.load("download.jpg").convert(),
    (200, 200)
)
square_rect = square.get_rect(center=(screen_width / 2, screen_height / 2 - 30))

def game_loop():
    clock = pygame.time.Clock()
    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

    
        display.blit(bg, (0, 0))
        display.blit(square, square_rect)

        pygame.display.update()
        clock.tick(60)  

    pygame.quit()


game_loop()