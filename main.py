import pygame
from states.main_menu import main_menu

pygame.init()
screen = pygame.display.set_mode((1920, 1080))
clock = pygame.time.Clock()
running = True
state = "MAIN_MENU"

while running == True:
    events = pygame.event.get()
    for event in events:
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                running = False

    if state == "MAIN_MENU":
        main_menu(screen, events)
    pygame.display.flip()
    clock.tick(60)

pygame.quit()