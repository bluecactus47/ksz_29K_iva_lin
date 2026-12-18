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
        
        self.background_image = pygame.image.load("gamefiles/images/dojo_background.jpeg").convert()
        self.background_image = pygame.transform.scale(self.background_image, (self.screen_width, self.screen_height))
        
class ingredient(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()

class pufferfish(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()


# Funktionsdefinitionen

def draw_game():
    game.screen.blit(game.background_image, (0, 0))

def set_mode(modus):
    pass


# Globale variablen initialisieren

game = Game()

ingredient_sprites = pygame.sprite.Group()
pufferfish_sprites = pygame.sprite.Group()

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