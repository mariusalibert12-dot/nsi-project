import pygame
from collision import Collision


class Player:
    """Joueur fluide avec positions décimales, gravité, saut et collisions."""

    def __init__(self, x: float, y: float):
        self.pos_x = float(x)
        self.pos_y = float(y)
        self.rect = pygame.Rect(int(self.pos_x), int(self.pos_y), 64, 128)  # Taille du joueur

        self.image = pygame.image.load("player_test.png").convert_alpha()
        self.image = pygame.transform.scale(self.image, (self.rect.width, self.rect.height))
        self.vitesse_x = 5.0
        self.vitesse_y = 0.0
        self.gravite = 0.8
        self.force_saut = -14.0
        self.sur_sol = False

    def set_position(self, x: float, y: float):
        """Place le joueur aux coordonnées (x, y)."""
        self.pos_x = float(x)
        self.pos_y = float(y)
        self.vitesse_y = 0.0
        self.sur_sol = False
        self.rect.topleft = (int(self.pos_x), int(self.pos_y))

    def update(self, collision: Collision | None = None):
        touches = pygame.key.get_pressed()

        # 1. Déplacement horizontal fluide
        dx = 0.0
        if touches[pygame.K_LEFT] or touches[pygame.K_q]:
            dx -= self.vitesse_x
        if touches[pygame.K_RIGHT] or touches[pygame.K_d]:
            dx += self.vitesse_x

        self.pos_x += dx
        self.rect.x = int(round(self.pos_x))

        # Vérifie les murs sur les côtés (en ignorant le sol sous les pieds)
        if collision:
            self.rect.y -= 1
            if collision.touche_solide(self.rect):
                self.pos_x -= dx
                self.rect.x = int(round(self.pos_x))
            self.rect.y += 1

        # 2. Saut si posé au sol
        if self.sur_sol and (touches[pygame.K_SPACE] or touches[pygame.K_z] or touches[pygame.K_UP]):
            self.vitesse_y = self.force_saut
            self.sur_sol = False

        # 3. Gravité et déplacement vertical
        self.vitesse_y += self.gravite
        self.pos_y += self.vitesse_y
        self.rect.y = int(round(self.pos_y))
        self.sur_sol = False

# 4. Collision avec le sol ou le plafond
        if collision and collision.touche_solide(self.rect):
            for tuile, _mask_tuile in collision.get_tuiles_proches(self.rect):
                if self.rect.colliderect(tuile):
                    if self.vitesse_y > 0:
                        self.rect.bottom = tuile.top
                        self.pos_y = float(self.rect.y)
                        self.sur_sol = True
                    elif self.vitesse_y < 0:
                        self.rect.top = tuile.bottom
                        self.pos_y = float(self.rect.y)
                    self.vitesse_y = 0.0
                    break

    def draw(self, screen: pygame.Surface, camera_x: float, camera_y: float):
        screen.blit(self.image, (self.rect.x - int(camera_x), self.rect.y - int(camera_y)))