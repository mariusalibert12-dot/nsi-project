from pathlib import Path
import pygame
import pytmx
from pytmx.util_pygame import load_pygame


class Map:
    """Charge et affiche la carte Tiled rapidement."""

    def __init__(self, width: int, height: int) -> None:
        self.width = width
        self.height = height
        self.all_objects = []
        self.tmx_data: pytmx.TiledMap | None = None

    def load_map(self) -> None:
            # Construit le chemin vers map.tmx depuis l'emplacement du fichier map.py.
            map_path = Path(__file__).resolve().parent / "assetts" / "map" / "map.tmx"
            # Charge la carte et ses ressources avec Pygame.
            self.tmx_data = load_pygame(str(map_path))
            self.all_objects = []

            # Convertit chaque image de tuile une seule fois pour accélérer l'affichage.
            if pygame.display.get_surface() is not None:
                for gid, surf in enumerate(self.tmx_data.images):
                    if isinstance(surf, pygame.Surface):
                        self.tmx_data.images[gid] = surf.convert_alpha()

            # Parcourt les calques pour récupérer les groupes d'objets Tiled.
            for layer in self.tmx_data.layers:
                if isinstance(layer, pytmx.TiledObjectGroup):
                    self.all_objects.extend(layer)

    def render_map(self, screen: pygame.Surface, camera_x: float = 0, camera_y: float = 0) -> None:
        if self.tmx_data is None:
            return

        tw = self.tmx_data.tilewidth
        th = self.tmx_data.tileheight
        cam_x = int(camera_x)
        cam_y = int(camera_y)

        # Calcule uniquement la zone de cases (x, y) visible à l'écran
        col_start = max(0, cam_x // tw)
        col_end = min(self.tmx_data.width, (cam_x + self.width) // tw + 2)
        row_start = max(0, cam_y // th)
        row_end = min(self.tmx_data.height, (cam_y + self.height) // th + 2)

        for layer in self.tmx_data.visible_layers:
            if isinstance(layer, pytmx.TiledTileLayer):
                for y in range(row_start, row_end):
                    for x in range(col_start, col_end):
                        gid = layer.data[y][x]
                        if gid:
                            tile = self.tmx_data.get_tile_image_by_gid(gid)
                            if tile is not None:
                                screen.blit(tile, (x * tw - cam_x, y * th - cam_y))

    def get_all_interaction_objects(self) -> list:
        return self.all_objects

    def get_object_by_name(self, name: str):
        for obj in self.all_objects:
            if obj.name == name:
                return obj
        return None