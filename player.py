import pygame
class Player:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.width = 50
        self.height = 50
        self.color = (255, 0, 0)
        self.speed = 5
    def move(self, keys):
        if keys[pygame.K_LEFT]:
            self.x -= self.speed
        if keys[pygame.K_RIGHT]:
            self.x += self.speed
        if keys[pygame.K_UP]:
            self.y -= self.speed
        if keys[pygame.K_DOWN]:
            self.y += self.speed
        if self.x < 0:
            self.x = 0
        if self.x > 750:
            self.x = 750
        if self.y < 60:
            self.y = 60
        if self.y > 450:
            self.y = 450
    def draw(self, screen):
        pygame.draw.rect(
            screen,
            self.color,
            (self.x, self.y, self.width, self.height)
        )
        pygame.draw.circle(screen, (0, 0, 0), (self.x + 15, self.y + 18), 5)
        pygame.draw.circle(screen, (0, 0, 0), (self.x + 35, self.y + 18), 5)
        pygame.draw.arc(
            screen,
            (0, 0, 0),
            (self.x + 12, self.y + 25, 26, 18),
            3.14,
            0,
            2
        )
