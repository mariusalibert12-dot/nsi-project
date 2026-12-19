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
        map_path = Path(__file__).resolve().parent / "assetts" / "map" / "map.tmx"
        self.tmx_data = load_pygame(str(map_path))
        self.all_objects = []

        # Convertit chaque image de tuile une seule fois pour accélérer les blits
        if pygame.display.get_surface() is not None:
            for gid, surf in enumerate(self.tmx_data.images):
                if isinstance(surf, pygame.Surface):
                    self.tmx_data.images[gid] = surf.convert_alpha()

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

        blit = screen.blit
        images = self.tmx_data.images

        for layer in self.tmx_data.visible_layers:
            if isinstance(layer, pytmx.TiledTileLayer):
                data = layer.data
                for y in range(row_start, row_end):
                    row = data[y]
                    dest_y = y * th - cam_y
                    for x in range(col_start, col_end):
                        gid = row[x]
                        if gid and gid < len(images):
                            tile = images[gid]
                            if tile is not None:
                                blit(tile, (x * tw - cam_x, dest_y))

    def get_all_interaction_objects(self) -> list:
        return self.all_objects

    def get_object_by_name(self, name: str):
        for obj in self.all_objects:
            if obj.name == name:
                return obj
        return None