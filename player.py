
import pygame
from main import Game

class Player(pygame.sprite.Sprite):
    def __init__(self,game):
        super().__init__()
        self.game = game

        self.attack=10
        self.velocity=5


        # Variables pour le saut et la gravité
        self.gravity = 0.8
        self.jump_velocity = -15  # Vitesse d'impulsion vers le haut (négatif vers le haut)
        self.velocity_y = 0  # Vitesse verticale courante
        self.is_jumping = False




        self.image=pygame.image.load('player.png')
        self.image = pygame.transform.scale(self.image, (128, 128))
        self.rect = self.image.get_rect()
        # Départ juste au-dessus du sol de la zone du niveau.
        self.rect.y=352
        # Démarre dans la zone de la carte qui contient des tuiles.
        self.rect.x=2400
        self.screen = pygame.display.get_surface()




    def right_move(self):
        # Déplace le joueur vers la droite, même s'il touche un monstre.
        self.move_horizontal(self.velocity)

    def left_move(self):
        # Déplace le joueur vers la gauche, même s'il touche un monstre.
        self.move_horizontal(-self.velocity)

    def move_horizontal(self, distance):
        """Déplace le joueur et le bloque contre les tuiles solides du TMX."""
        self.rect.x += int(distance)
        for tile in self.game.tile_map.solid_rects:
            if self.rect.colliderect(tile):
                if distance > 0:
                    self.rect.right = tile.left
                elif distance < 0:
                    self.rect.left = tile.right
        self.rect.clamp_ip(self.game.tile_map.world_rect)

    def jump(self):
        # On ne peut sauter que si l'on n'est pas déjà en train de sauter
        if not self.is_jumping:
            self.velocity_y = self.jump_velocity
            self.is_jumping = True


    def update(self):
        # Actualise le saut, la gravité et le dash du joueur.
        self.fall()


    def fall(self):
        # Applique la gravité en continu
        self.velocity_y = min(self.velocity_y + self.gravity, 20)
        self.rect.y += int(round(self.velocity_y))
        landed = False
        for tile in self.game.tile_map.solid_rects:
            if self.rect.colliderect(tile):
                if self.velocity_y > 0:
                    self.rect.bottom = tile.top
                    landed = True
                elif self.velocity_y < 0:
                    self.rect.top = tile.bottom
                self.velocity_y = 0
        self.is_jumping = not landed

    
