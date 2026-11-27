import pygame
from manic_minelayers import manicminelayers

T = 70  
COULEURS = {0: (255, 255, 255), 1: (0, 0, 255), 2: (255, 0, 0), 3: (0, 160, 0)}

jeu = manicminelayers(type_j1="human", type_j2="human")
pygame.init()
ecran = pygame.display.set_mode((jeu.get_n() * T, jeu.get_m() * T + 60))

def dessiner(partie):
    ecran.fill((0, 0, 0))
    for i, ligne in enumerate(partie.get_plateau()):
        for j, valeur in enumerate(ligne):
            pygame.draw.rect(ecran, COULEURS[valeur], (j * T + 2, i * T + 2, T - 4, T - 4))
    pygame.display.flip()
    pygame.time.wait(300)

def attendre_clic():
    pygame.event.clear(pygame.MOUSEBUTTONDOWN)  
    while True:
        evenement = pygame.event.wait()
        if evenement.type == pygame.QUIT:
            pygame.quit()
            raise SystemExit
        if evenement.type == pygame.MOUSEBUTTONDOWN:
            x, y = evenement.pos
            return y // T, x // T


for numero in (1, 2):
    joueur = jeu.get_joueur(numero)
    if hasattr(joueur, "set_clic"):
        joueur.set_clic(attendre_clic)


gagnant = jeu.jouer_partie(affichage=False, dessiner=dessiner)

if gagnant == 0:
    message = "Match nul !"
else:
    message = "Le joueur " + str(gagnant) + " a gagné !"
ecran.blit(pygame.font.SysFont(None, 50).render(message, True, (255, 255, 0)), (10, jeu.get_m() * T + 15))
pygame.display.flip()

while pygame.event.wait().type != pygame.QUIT: 
    pass