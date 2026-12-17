import pygame

# Joueur : position x, position y, largeur, hauteur 
joueur = pygame.Rect(375, 520, 50, 50)
VITESSE_JOUEUR = 1

#Deplacement du joueur
touches = pygame.key.get_pressed()
if touches[pygame.K_LEFT] or touches[pygame.K_q]: 
    joueur.x -= VITESSE_JOUEUR 
if touches[pygame.K_RIGHT] or touches[pygame.K_d]:
    joueur.x += VITESSE_JOUEUR
if touches[pygame.K_ESCAPE]: