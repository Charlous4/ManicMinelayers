import random

class glouton:
    def __init__(self, jeu, joueur):
        self._jeu = jeu
        self._joueur = joueur

    # Choisi son placement
    def choisir_placement(self):
        return random.randrange(self._jeu.get_m())

    def evaluer_coup_immediat(self, coup):
        copie_jeu = self._jeu.copie()
        copie_jeu.jouer_coup(coup, self._joueur)
        adversaire = 3 - self._joueur
        mes_coups = len(copie_jeu.get_coups_legaux(self._joueur))
        coups_adv = len(copie_jeu.get_coups_legaux(adversaire))
        
        return mes_coups - coups_adv

    def choisir_coup(self):
        coups_legaux = self._jeu.get_coups_legaux(self._joueur)
        if not coups_legaux:
            return None

        meilleur_score = float('-inf')
        meilleurs_coups = []

        for coup in coups_legaux:
            score = self.evaluer_coup_immediat(coup)
            if score > meilleur_score:
                meilleur_score = score
                meilleurs_coups = [coup]
            elif score == meilleur_score:
                meilleurs_coups.append(coup)

        return random.choice(meilleurs_coups)