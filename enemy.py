import pygame

class Enemy:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.width = 50
        self.height = 50
        self.color = (130, 0, 180)
        self.speed_x = 3
        self.speed_y = 2

    def move(self):
        self.x += self.speed_x
        self.y += self.speed_y

        if self.x > 750 or self.x < 0:
            self.speed_x = -self.speed_x

        if self.y > 450 or self.y < 100:
            self.speed_y = -self.speed_y

    def draw(self, screen):
        pygame.draw.rect(
            screen,
            self.color,
            (self.x, self.y, self.width, self.height)
        )