import pygame

class Button:
    def __init__(self, x, y, width, height, text, font, colour, text_colour, action):
        self.rect = pygame.Rect(x, y, width, height)
        self.text = text
        self.font = font
        self.colour = colour
        self.text_colour = text_colour
        self.text.screen = font.render(text, True, text_colour)
        self.text.rect = self.text_screen.get_rect(center=self.rect.center)
        self.action = action

    def draw(self, screen):
        pygame.draw.rect(screen, self.colour, self.rect)
        screen.blit(self.text_surface, self.text_rect)

    def event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if self.rect.collidepoint(event.pos):
                self.action()

