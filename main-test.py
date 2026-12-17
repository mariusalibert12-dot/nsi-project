import pygame
import random
pygame.init()

LARGEUR = 800
HAUTEUR = 600
meteorites = []
etoiles = []
VITESSE_METEORITE = 2
VITESSE_ETOILE = 1
compteur_meteorites = 0 
compteur_etoiles = 0
perdu = False
vie = 3

ecran = pygame.display.set_mode((LARGEUR, HAUTEUR))
pygame.display.set_caption("Jeu d'esquive")

joueur = pygame.Rect(375, 520, 50, 50)
COULEUR_JOUEUR = (70, 200, 140)
VITESSE_JOUEUR = 3

meteorites.append(pygame.Rect(200, 0, 30, 30))

en_cours = True
debut_partie = pygame.time.get_ticks()
score = 0
while en_cours:
    for evenement in pygame.event.get():
        if evenement.type == pygame.QUIT:
            en_cours = False
    
    touches = pygame.key.get_pressed()
    if touches[pygame.K_LEFT] or touches[pygame.K_q]:
        joueur.x -= VITESSE_JOUEUR
    if touches[pygame.K_RIGHT] or touches[pygame.K_d]:
        joueur.x += VITESSE_JOUEUR
    if touches[pygame.K_UP] or touches[pygame.K_z]:
        joueur.y -= VITESSE_JOUEUR
    if touches[pygame.K_DOWN] or touches[pygame.K_s]:
        joueur.y += VITESSE_JOUEUR
        
    if joueur.left < 0:
        joueur.left = 0
    if joueur.right > LARGEUR:
        joueur.right = LARGEUR
    if joueur.top < 0:
        joueur.top = 0
    if joueur.bottom > HAUTEUR:
        joueur.bottom = HAUTEUR
        
    compteur_meteorites += 1
    if compteur_meteorites >= 500:
        x = random.randint(0, LARGEUR - 30)
        meteorites.append(pygame.Rect(x, 30, 30, 30))
        compteur_meteorites = 0
    
    compteur_etoiles += 1
    if compteur_etoiles >= 1000:
        x = random.randint(0, LARGEUR - 30)
        etoiles.append(pygame.Rect(x, 30, 30, 30))
        compteur_etoiles = 0

    

    ecran.fill((20,25,45))
    
    for meteorite in meteorites:
        meteorite.y += VITESSE_METEORITE
    
    for etoile in etoiles:
        etoile.y += VITESSE_ETOILE
        
    for etoile in etoiles[:]:
        if joueur.colliderect(etoile):
            etoiles.remove(etoile)
            vie += 2
    
    police = pygame.font.Font(None, 36)
    if not perdu:
        for meteorite in meteorites[:]:
            if joueur.colliderect(meteorite):
                meteorites.remove(meteorite)
                vie -= 1
                joueur.x = 375
                joueur.y = 520
                if vie <= 0:
                    perdu = True
                break
            
    if not perdu:
        score = (pygame.time.get_ticks() - debut_partie) // 1000
    texte_score = police.render(f"Score: {score}", True, (255, 255, 255))
    ecran.blit(texte_score, (15, 15))
    
    if vie <= 0:
        texte_perdu = police.render("Vous avez perdu !", True, (255, 80, 80))
        ecran.blit(texte_perdu, (LARGEUR // 2 - 100, HAUTEUR // 2))
        
    text_vie = police.render(f"Vies: {vie}", True, (255, 255, 255))
    ecran.blit(text_vie, (15, 50))
    
    for meteorite in meteorites[:]:
        if meteorite.top > HAUTEUR:
            meteorites.remove(meteorite)
            
    for etoile in etoiles[:]:
        if etoile.top > HAUTEUR:
            etoiles.remove(etoile)

    pygame.draw.rect(ecran, COULEUR_JOUEUR, joueur)
    for meteorite in meteorites:
        pygame.draw.ellipse(ecran, (230, 110, 70), meteorite)
    
    for etoile in etoiles:
        pygame.draw.ellipse(ecran, (255, 255, 0), etoile)
    
    pygame.display.flip()
    
    
pygame.quit()