import pygame
import pytmx


class Collision:
    """Stocke les tuiles du calque 'sol' dans une grille pour tester vite."""

    def __init__(self, tmx_data: pytmx.TiledMap, nom_calque: str = "sol"):
        self.tile_w = tmx_data.tilewidth
        self.tile_h = tmx_data.tileheight
        # Dictionnaire : (colonne, ligne) -> (pygame.Rect, pygame.Mask)
        self.solides: dict[tuple[int, int], tuple[pygame.Rect, pygame.Mask]] = {}

        calque = tmx_data.get_layer_by_name(nom_calque)
        for x, y, image in calque.tiles():
            if image:
                rect = pygame.Rect(x * self.tile_w, y * self.tile_h, self.tile_w, self.tile_h)
                mask = pygame.mask.from_surface(image)
                self.solides[(x, y)] = (rect, mask)

    def get_tuiles_proches(self, rect_perso: pygame.Rect) -> list[tuple[pygame.Rect, pygame.Mask]]:
        """Renvoie uniquement les tuiles solides autour du joueur."""
        min_col = max(0, rect_perso.left // self.tile_w - 1)
        max_col = rect_perso.right // self.tile_w + 1
        min_row = max(0, rect_perso.top // self.tile_h - 1)
        max_row = rect_perso.bottom // self.tile_h + 1

        proches = []
        for col in range(min_col, max_col + 1):
            for row in range(min_row, max_row + 1):
                tuile = self.solides.get((col, row))
                if tuile:
                    proches.append(tuile)
        return proches

    def touche_solide(self, rect_perso: pygame.Rect, mask_perso: pygame.Mask | None = None) -> bool:
        """Renvoie True si le joueur touche une tuile solide proche."""
        for rect_tuile, mask_tuile in self.get_tuiles_proches(rect_perso):
            if rect_perso.colliderect(rect_tuile):
                if mask_perso is None:
                    return True
                offset = (rect_perso.x - rect_tuile.x, rect_perso.y - rect_tuile.y)
                if mask_tuile.overlap(mask_perso, offset):
                    return True
        return False