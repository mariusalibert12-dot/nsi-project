import pytmx
import pygame

fall = True
col_gauche=False
col_droite=False
col_haut=False
col_bas=False

class Collision:

    # charge la map
    tmx_data = pytmx.load_pygame("assetts/map/map.tmx")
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
                fall = False
                if vit_gauche == 1:
                    col_gauche=True
                if vit_droite == 1:
                    col_droite=True
                if  vit_haut == 1:
                    col_haut = True
                if vit_bas == 1:
                    col_bas=True

    


class Gravité(self):
    if jump == False:
        if fall == True:
            self.y -= 50
            vit_bas=1
        else:
            vit_bas=0


    
