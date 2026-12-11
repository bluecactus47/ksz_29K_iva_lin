import pygame
import random

# Pygame initalisieren
pygame.init()

####################################################################################
# Baupläne (=Klassendefinitionen)
# ----------------------------------------------------------------------------------
class Game:
    def __init__(self):
        self.screen_width = 800
        self.screen_height = 600
        self.screen = pygame.display.set_mode((self.screen_width, self.screen_height))
        pygame.display.set_caption("Fruit Slicer")
        self.clock = pygame.time.Clock()

        # TODO: Schrift laden (Texte)
        # TODO: Variablen für Spielzustand, Score, Leben, Startzeit, Modus


class Fruit(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        # TODO: image (zuerst Platzhalter), rect
        # TODO: zufällige Startposition unten (randrange)
        # TODO: Geschwindigkeit nach oben (speed_y) und zur Seite (speed_x)

    def update(self):
        # TODO: bewegen
        # TODO: Schwerkraft: speed_y etwas grösser machen
        pass


class Bomb(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        # TODO: gleich aufgebaut wie Fruit

    def update(self):
        # TODO: gleich wie Fruit
        pass


####################################################################################
# Funktionsdefinitionen
# ----------------------------------------------------------------------------------
def set_mode(modus):
    # TODO: Leben, Zeitlimit, Bomben-Chance, Tempo je nach Modus setzen (if / elif)
    pass

def start_game():
    # TODO: Score, Leben, Startzeit zurücksetzen, Gruppen leeren
    pass

def spawn_object():
    # TODO: zufällig Frucht oder Bombe erstellen und zur Gruppe hinzufügen
    pass

def draw_text(text, x, y):
    # TODO: Text rendern und mit blit zeichnen
    pass


####################################################################################
# Globale variablen initialisieren
# ----------------------------------------------------------------------------------
game = Game()

fruit_sprites = pygame.sprite.Group()
bomb_sprites = pygame.sprite.Group()

# TODO: Zeit des letzten Spawns (get_ticks)


####################################################################################
# Spielschleife
# ----------------------------------------------------------------------------------
is_game_running = True
while is_game_running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            is_game_running = False

    # ---- Eingaben --------------------------------------------------------------
    keys = pygame.key.get_pressed()
    # TODO: Tasten 1 bis 4 (Menü), ESC (zurück zum Menü)
    # TODO: Mausposition und Maustaste (steht in der Befehlsübersicht)

    # ---- Menü ------------------------------------------------------------------
    # TODO: if zustand == "menu": Titel und Modi zeichnen

    # ---- Spiel -----------------------------------------------------------------
    # TODO: if zustand == "spiel":
    #   - neue Objekte erzeugen (Zeit prüfen)
    #   - Früchte und Bomben bewegen (update)
    #   - Schneiden prüfen (colliderect), Score erhöhen, kill()
    #   - Frucht unten raus -> Leben abziehen, kill()
    #   - Bombe geschnitten -> Game Over
    #   - Zeitlimit prüfen
    #   - zeichnen: Hintergrund, Objekte, Score, Leben/Zeit

    # ---- Schluss ---------------------------------------------------------------
    # TODO: if zustand == "ende": Game Over, Punkte, Highscore, Nochmals / Menü

    pygame.display.update()
    game.clock.tick(60)

pygame.quit()