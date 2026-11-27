from manic_minelayers import manicminelayers 
import math
class minMax:
    def __init__(self, jeu: manicminelayers, joueur: int = 1, profondeur_max: int = 4, elagage: bool = True):
        self._jeu = jeu
        self._joueur = joueur  # numéro du joueur contrôlé (1 = MAX, 2 = MIN)
        self._profondeur_max = profondeur_max
        self._elagage = elagage

    # appelé uniquement quand la position est finale
    def utilite(self, position: manicminelayers) -> float:
        _, gagnant = position.est_finale()
        if gagnant == 1:
            return 1000
        if gagnant == 2:
            return -1000
        return 0  # Match nul

    # toujours du point de vue du Joueur 1 (MAX)
    # différence de mobilité : plus un joueur a de cases accessibles, mieux c'est
    def heuristique(self, position: manicminelayers) -> float:
        return float(len(position.get_coups_legaux(1)) - len(position.get_coups_legaux(2)))

    #ça cree etretourne positionNouvelle en jouant coup
    def joueCoup(self, position: manicminelayers, joueur: int, coup: tuple[int, int]) -> manicminelayers:
        position_nouvelle = position.copie()
        position_nouvelle.jouer_coup(coup, joueur)
        return position_nouvelle

    # minmax avec élagage alpha-beta optionnel
    def executer_minMax(
        self,
        position: manicminelayers,
        joueur: int,
        profondeur: int,
        alpha: float = -math.inf,
        beta: float = math.inf
    ) -> tuple[float, tuple[int, int] | None]:

        if position.est_finale()[0]:
            return self.utilite(position), None

        elif profondeur == 0:
            return self.heuristique(position), None

        elif joueur == 1:  # MAX
            valeurMaxi = -math.inf
            coupMaxi = None
            for coup in position.get_coups_legaux(joueur):
                positionNouvelle = self.joueCoup(position, joueur, coup)
                valeur, _ = self.executer_minMax(positionNouvelle, 2, profondeur - 1, alpha, beta)

                if valeur > valeurMaxi:
                    valeurMaxi = valeur
                    coupMaxi = coup

                if self._elagage:
                    alpha = max(alpha, valeur)
                    if valeur >= beta:
                        return valeurMaxi, coupMaxi
            return valeurMaxi, coupMaxi

        else:  # MIN
            valeurMini = math.inf
            coupMini = None
            for coup in position.get_coups_legaux(joueur):
                positionNouvelle = self.joueCoup(position, joueur, coup)
                valeur, _ = self.executer_minMax(positionNouvelle, 1, profondeur - 1, alpha, beta)

                if valeur < valeurMini:
                    valeurMini = valeur
                    coupMini = coup

                if self._elagage:
                    beta = min(beta, valeur)
                    if valeur <= alpha:
                        return valeurMini, coupMini
            return valeurMini, coupMini

    # méthode commune aux trois classes de joueurs
    def choisir_coup(self):
        _, coup = self.executer_minMax(self._jeu, self._joueur, self._profondeur_max)
        return coup

    def choisir_placement(self):
        return 0