import pygame

class Button:
    def __init__(self, x, y, width, height, text, font, colour, text_colour, action, hover_colour=None, hover_scale=1.0):
        self.rect = pygame.Rect(x, y, width, height)
        self.text = text
        self.font = font
        self.colour = colour
        self.text_colour = text_colour
        self.text_screen = font.render(text, True, text_colour)
        self.text_rect = self.text_screen.get_rect(center=self.rect.center)
        self.action = action
        self.hover_colour = hover_colour

        textnew_width = int(self.text_screen.get_width() * hover_scale)
        textnew_height = int(self.text_screen.get_height() * hover_scale)
        self.hover_text_screen = pygame.transform.smoothscale(self.text_screen, (textnew_width, textnew_height))
        self.hover_text_rect = self.hover_text_screen.get_rect(center=self.rect.center)

        boxnew_width = int(self.rect.width * (hover_scale - 1))
        boxnew_height = int(self.rect.height * (hover_scale - 1))
        self.hover_rect = self.rect.inflate(boxnew_width, boxnew_height)

        self.is_hovered = False

    def draw(self, screen):
        if self.is_hovered:
            draw_colour = self.hover_colour if self.hover_colour is not None else self.colour
            pygame.draw.rect(screen, draw_colour, self.hover_rect)
            screen.blit(self.hover_text_screen, self.hover_text_rect)
        else:
            pygame.draw.rect(screen, self.colour, self.rect)
            screen.blit(self.text_screen, self.text_rect)

    def event(self, event):
        if event.type == pygame.MOUSEMOTION:
            self.is_hovered = self.rect.collidepoint(event.pos)

        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if self.rect.collidepoint(event.pos):
                self.action()

