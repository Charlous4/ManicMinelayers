from manic_minelayers import manicminelayers
import random
class stupidBot():
    def __init__(self, jeu: manicminelayers, joueur: int = 2):
        self._jeu = jeu
        self._joueur = joueur

    #Choisi parmi les coups possibles
    def choisir_coup(self):
        return random.choice(self._jeu.get_coups_legaux(self._joueur))

    # Choisi le palcement de départ
    def choisir_placement(self):
        return random.randrange(self._jeu.get_m())


    