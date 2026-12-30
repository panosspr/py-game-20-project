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
        pygame.draw.circle(screen, (0, 0, 0), (self.x + 15, self.y + 18), 5)
        pygame.draw.circle(screen, (0, 0, 0), (self.x + 35, self.y + 18), 5)
        pygame.draw.line(screen, (0, 0, 0), (self.x + 12, self.y + 12), (self.x + 20, self.y + 16), 2)
        pygame.draw.line(screen, (0, 0, 0), (self.x + 38, self.y + 12), (self.x + 30, self.y + 16), 2)
        pygame.draw.arc(
            screen,
            (0, 0, 0),
            (self.x + 12, self.y + 32, 26, 18),
            0,
            3.14,
            2
        )
