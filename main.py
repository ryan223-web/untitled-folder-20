import pygame


pygame.init()

screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Pygame Example")

clock = pygame.time.Clock()
font = pygame.font.SysFont("arial", 32)

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill((30, 30, 30))
    pygame.draw.rect(screen, (0, 180, 255), (100, 120, 250, 150))

    text = font.render("Hello, Pygame!", True, (255, 255, 255))
    screen.blit(text, (120, 185))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
