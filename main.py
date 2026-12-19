import sys
import pygame
from collision import Collision
from map import Map
from player import Player


class Game:
    """Lance le jeu et gère la boucle principale."""

    def __init__(self):
        pygame.init()
        self.width = 800
        self.height = 600
        # Création de la fenêtre
        self.screen = pygame.display.set_mode((self.width, self.height))
        # Horloge pour bloquer le jeu à 60 images par seconde
        self.clock = pygame.time.Clock()
        self.running = True

        self.map = Map(self.width, self.height)
        self.player = Player(100, 100)
        self.collision = None
        # Position de la caméra
        self.camera_x = 0
        self.camera_y = 0
        self.background = pygame.image.load("space_background.png").convert()
        self.background = pygame.transform.scale(self.background, (self.width, self.height))

    def update(self):
        """Met à jour le joueur et la caméra."""
        self.player.update(self.collision)
        # Centre la caméra sur le joueur
        self.camera_x = self.player.rect.centerx - self.width // 2
        self.camera_y = self.player.rect.centery - self.height // 2

    def draw(self):
        """Dessine le fond, la carte puis le joueur."""
        self.screen.blit(self.background, (0, 0)) 
        self.map.render_map(self.screen, self.camera_x, self.camera_y)
        self.player.draw(self.screen, self.camera_x, self.camera_y)
        pygame.display.flip()  # Met à jour l'affichage de la fenêtre

    def run(self):
        """Boucle principale du jeu."""
        self.map.load_map()  # Charge la carte Tiled
        self.map.get_all_interaction_objects()  # Récupère les objets de la carte

        # Prépare les collisions à partir du calque "Sol"
        if self.map.tmx_data:
            self.collision = Collision(self.map.tmx_data, "sol")

        # Place le joueur au point "spawn" s'il existe dans Tiled
        spawn = self.map.get_object_by_name("spawn")
        if spawn:
            self.player.set_position(spawn.x, spawn.y)

        while self.running:
            # Gère les événements (ex : clic sur la croix pour fermer)
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False

            self.update()
            self.draw()
            self.clock.tick(60)  # 60 FPS max
            print(f"{int(self.clock.get_fps())} fps")  # Affiche le nombre d'images par seconde dans la console

        # Ferme proprement Pygame et le programme
        pygame.quit()
        sys.exit()


if __name__ == "__main__":
    Game().run()