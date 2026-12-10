import pygame
class Game:
    """Coordonne l'initialisation, les entrées, les mises à jour et l'affichage."""

    def __init__(self):
        # Les groupes Pygame rassemblent les sprites par type. `pressed` mémorise
        # les touches maintenues, `running` contrôle la boucle et `clock` cadence
        # les images pour éviter que le jeu tourne à une vitesse excessive.
        self.all_monster = pygame.sprite.Group()
        self.pressed = {}
        self.running = True
        self.clock = pygame.time.Clock()
        # Ouvre la fenêtre de jeu. Les images et la carte sont chargées après
        # l'initialisation de Pygame et avant le premier affichage.
        self.screen = pygame.display.set_mode((1080, 720))
       
        self.background = pygame.image.load('background.jpg')
        pygame.display.set_caption("full knight")
        # Construit le joueur (qui reçoit cette partie en paramètre), puis
        # l'ajoute au groupe utilisé pour détecter les contacts avec les monstres.
        self.player = Player(self)


    def run(self):
        """Boucle principale : événements, simulation, rendu, cadence."""
        while self.running:
            # Lit les commandes, met à jour les objets, dessine et limite les FPS.
            self.handle_events()
            self.update()
            self.display()
            self.clock.tick(60)



    def handle_events(self):

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                # Arrête la partie lorsque l'utilisateur ferme la fenêtre.
                self.running = False
                return
            elif event.type == pygame.KEYDOWN:
               self.pressed[event.key] = True
               # Mémorise l'appui : utile pour les mouvements maintenus.

               if event.key == pygame.K_SPACE:
                   self.player.jump()


            elif event.type == pygame.KEYUP:
                self.pressed[event.key] = False

       # if self.pressed.get(pygame.K_SPACE):
        #    self.player.jump()

        # Déplacement horizontal continu sur clavier AZERTY : D à droite, Q à gauche.
        if self.pressed.get(pygame.K_d):
            self.player.right_move()

        if self.pressed.get(pygame.K_q):
            self.player.left_move()




    def update(self):
        """Fait avancer la simulation d'une image et met à jour la caméra."""
        # Applique gravité, collisions verticales et déplacement du dash.
        self.player.fall()


    def display(self):
        """Dessine une image complète du jeu à partir des positions monde."""
        self.screen.blit(self.background, (0, 0))
        pygame.display.flip()



# Point de départ du programme : initialisation Pygame, création de Game,
# exécution jusqu'à la fermeture de la fenêtre, puis libération des ressources.
pygame.init()
game = Game()
game.run()
pygame.quit()