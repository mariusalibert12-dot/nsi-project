import pygame
import pytmx
from pytmx.util_pygame import load_pygame

class Map:
    def __init__(self, width: int, height: int) -> None:
        self.width = width
        self.height = height
        self.all_objects = []

    def load_map(self) :
        self.tmx_data = load_pygame("level_test.tmx")

        self.map_surface = pygame.Surface((self.width, self.height)).convert_alpha()
        self.render_map()

    def render_map(self) -> None:
        if self.tmx_data is None or self.map_surface is None:
            return

        self.map_surface.fill((0, 0, 0, 0))
        for layer in self.tmx_data.visible_layers:
            if isinstance(layer, pytmx.TiledTileLayer):
                for x, y, gid in layer.tiles():
                    tile = self.tmx_data.get_tile_image_by_gid(gid)
                    if tile:
                        pos_x = x * self.tmx_data.tilewidth
                        pos_y = y * self.tmx_data.tileheight
                        self.map_surface.blit(tile, (pos_x, pos_y))

    def get_all_interaction_objects(self) :
        """
        returne la liste de tous les objets d'interaction présents sur la carte.
        """
        pass

        

    def get_object_by_name(self, name: str):
        """
        return l'objet d'interaction correspondant au nom donné.
        Si aucun objet n'est trouvé, return None.
        """
        for obj in self.all_objects:
            if obj.name == name:
                return obj
        return None
        
