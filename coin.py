import pygame

class Coin:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.width = 20
        self.height = 20
        self.color = (255, 215, 0)
        self.visible = True
    def draw(self, screen):
        if self.visible:
            pygame.draw.circle(
                screen,
                self.color,
                (self.x + 10, self.y + 10),
                10
            )
