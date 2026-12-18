import pygame
import random

pygame.init()

class Game:
    def __init__(self):
        self.screen_width = 1100
        self.screen_height = 800
        self.screen = pygame.display.set_mode((self.screen_width, self.screen_height))
        pygame.display.set_caption("Sushi Slicer")
        self.clock = pygame.time.Clock()
        self.lives = 3
        self.score = 0
        
        self.background_image = pygame.image.load("gamefiles/images/Dojo.background.jpeg")
        self.background_image = pygame.transform.scale(self.background_image, (self.screen_width, self.screen_height))
        
class Ingredient(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()

class Pufferfish(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()


# Funktionsdefinitionen

def draw_game():


def set_mode(modus):
    pass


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
    
    draw_game()

    pygame.display.update()
    game.clock.tick(60)

pygame.quit()