import sys
import pygame
from map import Map

class Game:
    def __init__(self) -> None:
        pygame.init()
        self.width = 800
        self.height = 600
        self.screen = pygame.display.set_mode((self.width, self.height))
        pygame.display.set_caption("Fenêtre Blanche")
        self.clock = pygame.time.Clock()
        self.running = True
        self.bg_color = (255, 255, 255) 
        self.map = Map(self.width, self.height)

    def handle_events(self) -> None:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False

    def update(self, dt: float) -> None:
        # Mets ici la logique du jeu (déplacements, collisions, etc.)
        pass

    def draw(self) -> None:
        self.screen.fill(self.bg_color)
        # Mets ici tes éléments à afficher (sprites, textes, formes)
        pygame.display.flip()

    def run(self, fps: int = 60) -> None:
        self.map.load_map()  # Charge la carte au démarrage du jeu
        self.map.get_all_interaction_objects()  # Récupère tous les objets d'interaction de la carte
        self.map.render_map()  # Rendu initial de la carte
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