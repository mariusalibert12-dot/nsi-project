import sys
import pygame
from map import Map
from player import Player

class Game:
    def __init__(self) -> None:
        pygame.init()
        self.width = 800
        self.height = 600
        self.screen = pygame.display.set_mode((self.width, self.height))
        pygame.display.set_caption("Feenêtre Blanche")
        self.clock = pygame.time.Clock()
        self.running = True
        self.bg_color = (255, 255, 255) 
        self.map = Map(self.width, self.height)
        self.player = Player(self.width / 2, self.height / 2)
        self.camera_x = 0
        self.camera_y = 0

    def handle_events(self) -> None:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False

    def update(self, dt: float) -> None:
        if self.map.tmx_data is None:
            return

        map_width = self.map.tmx_data.width * self.map.tmx_data.tilewidth
        map_height = self.map.tmx_data.height * self.map.tmx_data.tileheight
        self.player.update(dt, map_width, map_height)
        self.camera_x = max(
            0, min(self.player.rect.centerx - self.width // 2, map_width - self.width)
        )
        self.camera_y = max(
            0, min(self.player.rect.centery - self.height // 2, map_height - self.height)
        )

    def draw(self) -> None:
        self.screen.fill(self.bg_color)
        self.map.render_map(self.screen, self.camera_x, self.camera_y)
        self.player.draw(self.screen, self.camera_x, self.camera_y)
        pygame.display.flip()

    def run(self, fps: int = 60) -> None:
        self.map.load_map()  # Charge la carte au démarrage du jeu
        self.map.get_all_interaction_objects()  # Récupère tous les objets d'interaction de la carte
        # Recherche le point de départ placé dans la carte Tiled.
        spawn = self.map.get_object_by_name("spawn")
        # Centre la caméra sur le point de départ si celui-ci existe.
        if spawn is not None:
            self.player.set_position(spawn.x, spawn.y)
            self.camera_x = int(spawn.x - self.width / 2)
            self.camera_y = int(spawn.y - self.height / 2)
        while self.running:
            dt = self.clock.tick(fps) / 1000.0  # Temps écoulé en secondes
            self.handle_events()
            self.update(dt)
            self.draw()

        pygame.quit()
        sys.exit()


if __name__ == "__main__":
    game = Game()
    game.run()