import pygame
import random

pygame.init()

class Game:
    def __init__(self):
        self.screen_width = 800
        self.screen_height = 600
        self.screen = pygame.display.set_mode((self.screen_width, self.screen_height))
        pygame.display.set_caption("Fruit Slicer")
        self.clock = pygame.time.Clock()
        self.lives = lives
        self.score

class Fruit(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()

class Bomb(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()


# Funktionsdefinitionen

def set_mode(modus):

# Globale variablen initialisieren

game = Game()

fruit_sprites = pygame.sprite.Group()
bomb_sprites = pygame.sprite.Group()

# Spielschleife

is_game_running = True
while is_game_running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            is_game_running = False

    pygame.display.update()
    game.clock.tick(60)

pygame.quit()