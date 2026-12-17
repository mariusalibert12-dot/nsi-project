import pygame

# Joueur : position x, position y, largeur, hauteur 
player = pygame.Rect(375, 520, 50, 50)
VITESSE_player = 100
vit_droite=0
vit_gauche=0
vit_haut=0
vit_bas=0

jump = False

#Deplacement du joueur
touches = pygame.key.get_pressed()
if col_gauche == False:
    if touches[pygame.K_LEFT] or touches[pygame.K_q]: 
        player.x -= VITESSE_player
        vit_gauche=1
    else:
        vit_gauche=0

if col_droite==False:
    if touches[pygame.K_RIGHT] or touches[pygame.K_d]:
        player.x += VITESSE_player
        vit_droite=1
    else:
        vit_droite=0

if col_haut == False:
    if jump == False:
        if touches[pygame.K_ESCAPE]:
            for i in range(15):
                player.y += 500
                vit_haut=1
                jump = True
        else:
            vit_haut=0