import pygame
from ui.button import Button

pygame.font.init()
main_font = pygame.font.SysFont("arial", 40)

def play_clicked():
    print("Play absolutely works")

play_button = Button(100, 100, 100, 50, "Play", main_font, "red", "white", play_clicked)

def main_menu(screen, events):
    screen.fill("black")
    for event in events:
        play_button.event(event)
    play_button.draw(screen)
