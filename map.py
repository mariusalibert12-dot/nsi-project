import pygame
import pytmx
from pytmx.util_pygame import load_pygame
from pathlib import Path

class Map:
    def __init__(self, width: int, height: int) -> None:
        # Taille de la fenêtre utilisée pour afficher la carte.
        self.width = width
        self.height = height
        # Liste des objets Tiled présents sur la carte.
        self.all_objects = []
        # Données de la carte chargées avec PyTMX.
        self.tmx_data = None

    def load_map(self) -> None:
        # Construit le chemin vers map.tmx depuis l'emplacement du fichier map.py.
        map_path = Path(__file__).resolve().parent / "assetts" / "map" / "map.tmx"
        # Charge la carte et ses ressources avec Pygame.
        self.tmx_data = load_pygame(str(map_path))
        self.all_objects = []

        # Parcourt les calques pour récupérer les groupes d'objets Tiled.
        for layer in self.tmx_data.layers:
            if isinstance(layer, pytmx.TiledObjectGroup):
                self.all_objects.extend(layer)

    def render_map(self, screen: pygame.Surface, camera_x: int = 0, camera_y: int = 0) -> None:
        # Ne fait rien si aucune carte n'a été chargée.
        if self.tmx_data is None:
            return

        # Parcourt les calques visibles de la carte.
        for layer in self.tmx_data.visible_layers:
            # Affiche seulement les calques contenant des tuiles.
            if isinstance(layer, pytmx.TiledTileLayer):
                for x, y, gid in layer.tiles():
                    # Certaines versions de PyTMX retournent directement une Surface.
                    if isinstance(gid, pygame.Surface):
                        tile = gid
                    else:
                        # Sinon, retrouve l'image de la tuile à partir de son GID.
                        tile = self.tmx_data.get_tile_image_by_gid(gid)
                    if tile:
                        # Convertit la position de la tuile dans la carte en pixels.
                        pos_x = x * self.tmx_data.tilewidth
                        pos_y = y * self.tmx_data.tileheight
                        # Applique le décalage de la caméra.
                        screen_x = pos_x - camera_x
                        screen_y = pos_y - camera_y
                        # Affiche uniquement les tuiles visibles à l'écran.
                        if (-self.tmx_data.tilewidth < screen_x < self.width
                                and -self.tmx_data.tileheight < screen_y < self.height):
                            screen.blit(tile, (screen_x, screen_y))

    def get_all_interaction_objects(self) -> list:
        """
        returne la liste de tous les objets d'interaction présents sur la carte.
        """
        # Retourne les objets chargés depuis les calques Tiled.
        return self.all_objects

    def get_object_by_name(self, name: str):
        """
        return l'objet d'interaction correspondant au nom donné.
        Si aucun objet n'est trouvé, return None.
        """
        # Parcourt tous les objets Tiled enregistrés.
        for obj in self.all_objects:
            if obj.name == name:
                # Retourne le premier objet correspondant au nom demandé.
                return obj
        # Aucun objet ne porte ce nom.
        return None
        
