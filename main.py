import pygame
import random

from player import Player
from enemy import Enemy
from coin import Coin
pygame.init()
WIDTH = 800
HEIGHT = 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Collect the Coins")
clock = pygame.time.Clock()
SKY = (135, 206, 235)
GROUND = (34, 139, 34)
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
YELLOW = (255, 215, 0)
font = pygame.font.Font(None, 36)
big_font = pygame.font.Font(None, 60)
player = Player(100, 430)
enemy = Enemy(600, 450)
coins = []
for i in range(10):
    x = random.randint(30, 750)
    y = random.randint(80, 440)
    coins.append(Coin(x, y))
score = 0
lives = 2
running = True
game_over = False
win = False
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_r and (game_over or win):
                player = Player(100, 430)
                enemy = Enemy(600, 450)
                coins = []
                for i in range(10):
                    x = random.randint(30, 750)
                    y = random.randint(80, 440)
                    coins.append(Coin(x, y))
                score = 0
                lives = 2
                game_over = False
                win = False
    if not game_over and not win:
        keys = pygame.key.get_pressed()
        player.move(keys)
        enemy.move()
        player_rect = pygame.Rect(
            player.x, player.y, player.width, player.height
        )
        for coin in coins:
            if coin.visible:
                coin_rect = pygame.Rect(
                    coin.x, coin.y, coin.width, coin.height
                )
                if player_rect.colliderect(coin_rect):
                    coin.visible = False
                    score += 1
        enemy_rect = pygame.Rect(
            enemy.x, enemy.y, enemy.width, enemy.height
        )
        if player_rect.colliderect(enemy_rect):
            lives -= 1
            player.x = 100
            player.y = 430
        if score == 10:
            win = True
        if lives == 0:
            game_over = True
    screen.fill(SKY)
    pygame.draw.rect(screen, GROUND, (0, 500, WIDTH, 100))
    pygame.draw.circle(screen, YELLOW, (700, 100), 45)
    player.draw(screen)
    enemy.draw(screen)
    for coin in coins:
        coin.draw(screen)
    score_text = font.render("Score: " + str(score), True, BLACK)
    lives_text = font.render("Lives: " + str(lives), True, BLACK)
    screen.blit(score_text, (20, 20))
    screen.blit(lives_text, (650, 20))
    if win:
        message = big_font.render("YOU WIN!", True, WHITE)
        screen.blit(message, (300, 260))
        restart_text = font.render("Press R to play again", True, BLACK)
        screen.blit(restart_text, (260, 330))
    if game_over:
        message = big_font.render("GAME OVER", True, WHITE)
        screen.blit(message, (260, 260))
        restart_text = font.render("Press R to try again", True, BLACK)
        screen.blit(restart_text, (260, 330))
    pygame.display.flip()
    clock.tick(60)
pygame.quit()
