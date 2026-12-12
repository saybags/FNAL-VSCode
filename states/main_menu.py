import pygame
from ui.button import Button

pygame.font.init()
main_font = pygame.font.SysFont("arial", 40)

state = "MAIN_MENU"

def play_clicked():
    print("Play absolutely works")

def settings_clicked():
    print("Settings absolutely works")

def exit_clicked():
    global state
    state = "EXIT"

play_button = Button(810, 500, 300, 70, "Play", main_font, "red", "white", play_clicked)
settings_button = Button(810, 650, 300, 70, "Settings", main_font, "red", "white", settings_clicked)
exit_button = Button(810, 800, 300, 70, "Exit", main_font, "red", "white", exit_clicked)

def main_menu(screen, events):
    screen.fill("black")
    for event in events:
        play_button.event(event)
        settings_button.event(event)
        exit_button.event(event)
    play_button.draw(screen)
    settings_button.draw(screen)
    exit_button.draw(screen)
    return state

