import pytmx
import pygame

fall = True


class Collision:

    # charge la map
    tmx_data = pytmx.load_pygame("map.tmx")
    tuiles_solides = []

    # On parcourt le calque nommé "Sol"
    calque_sol = tmx_data.get_layer_by_name("Sol")

    # On calcule la position en pixels de la tuile, on crée les rectangle et les masque qui y correspondent.
    for x, y, image in calque_sol.tiles():
        pos_x = x * tmx_data.tilewidth
        pos_y = y * tmx_data.tileheight

        rect = image.get_rect(topleft=(pos_x, pos_y))
        mask = pygame.mask.from_surface(image)

        tuiles_solides.append((rect, mask))

    for rect_tuile, mask_tuile in tuiles_solides:
    # 2. Test rapide : le perso est-il proche de cette tuile ?
    if rect_perso.colliderect(rect_tuile):
        
        # 3. Test précis au pixel près (idéal pour les tuiles en pente !)
        offset = (rect_perso.x - rect_tuile.x, rect_perso.y - rect_tuile.y)
        if mask_tuile.overlap(mask_perso, offset):
		    fall=False


class Gravité:
    if fall == True:
        self.y -= 1


    
