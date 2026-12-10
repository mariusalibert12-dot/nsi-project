import pygame


pygame.init()

largeur = 801
hauteur = 600
fenetre = pygame.display.set_mode((largeur, hauteur))
pygame.display.set_caption("Fenetre Pygame")

blanc = (255, 255, 255)
horloge = pygame.time.Clock()
en_cours = True

while en_cours:
    for evenement in pygame.event.get():
        if evenement.type == pygame.QUIT:
            en_cours = False

    fenetre.fill(blanc)
    pygame.display.flip()
    horloge.tick(60)

pygame.quit()
def marius():
    print("marius je t'aime")