from sommet import sommet
from manic_minelayers import manicminelayers
import random
import time
import math

class mcts:
    def __init__(self, jeu: manicminelayers, joueur: int = 1, iterations_max: int = 1000, temperature: float = math.sqrt(2), temps_max: float | None = None):
        self._jeu = jeu
        self._joueur = joueur                  # numéro du joueur contrôlé par l'IA
        self._iterations_max = iterations_max
        self._temperature = temperature        # constante C, √2 d'après le cours
        self._temps_max = temps_max            # en secondes ; None = seule la limite d'itérations compte

    # FONCTION sélectionUCT(arbre)
    def selection_uct(self, racine: sommet) -> sommet:
        # sommetCourant < racine(arbre)
        sommet_courant = racine
        # TANT QUE sommetCourant n'est pas une position finale FAIRE
        while not sommet_courant.est_finale():
            # SI sommetCourant n'est pas complètement déployé ALORS RETOURNER sommetCourant
            if not sommet_courant.est_completement_deploye():
                return sommet_courant
            # SINON sommetCourant < arg max sur x de UCB1(x)
            else:
                valeurs = [(enfant.ucb1(self._temperature), enfant) for enfant in sommet_courant.get_enfants()]
                valeur_max = max(v for v, _ in valeurs)
                # en cas d'égalité on tire un sommet au hasard parmi ceux ayant la valeur maximale
                sommet_courant = random.choice([e for v, e in valeurs if v == valeur_max])
        # RETOURNER sommetCourant
        return sommet_courant

    # FONCTION expansion(arbre, sommet)
    def expansion(self, sommet_selectionne: sommet) -> sommet:
        # cas non écrit dans le pseudo-code : une position finale n'a pas d'enfant,
        # on renvoie alors le sommet lui-même
        if sommet_selectionne.est_finale():
            return sommet_selectionne
        # choisir arbitrairement un enfant pas encore traité x de sommet
        coup = random.choice(sommet_selectionne.get_coups_non_traites())  # ici au hasard, comme dans la diapo UCT
        # ajouter x comme enfant de sommet dans arbre
        x = sommet_selectionne.ajouter_enfant(coup)
        # RETOURNER x
        return x

    # FONCTION simulation(sommet)
    # retourne le gagnant (1 ou 2) ou 0 en cas de match nul
    def simulation(self, nouveau_sommet: sommet):
        if nouveau_sommet.est_finale():
            return nouveau_sommet.get_gagnant()
        
        position = nouveau_sommet.get_position().copie()
        joueur = nouveau_sommet.get_joueur()
        
        while True:
            coups = position.get_coups_legaux(joueur)
            if not coups:
                fini, gagnant = position.est_finale()
                if fini:
                    return gagnant
                joueur = 3 - joueur
                continue

            coup = random.choice(coups)
            position.jouer_coup(coup, joueur)
            
            fini, gagnant = position.est_finale()
            if fini:
                return gagnant
            joueur = 3 - joueur

    # PROCÉDURE rétropropagation(arbre, sommet, résultat)
    def retropropagation(self, nouveau_sommet: sommet, resultat: int):
        # N(sommet) < N(sommet) + 1
        # SI résultat est une victoire pour le joueur correspondant au sommet ALORS U(sommet) < U(sommet) + 1
        nouveau_sommet.mettre_a_jour(resultat)
        # SI Parent(sommet) != None ALORS
        if nouveau_sommet.get_parent() is not None:
            # sommet < Parent(sommet)
            # rétropropagation(arbre, sommet, résultat)
            self.retropropagation(nouveau_sommet.get_parent(), resultat)

    # FONCTION meilleurCoup(arbre)
    # retourne le meilleur coup issu de la racine, ici on choisit le plus visité
    def meilleur_coup(self, racine: sommet) -> tuple[int, int]:
        # RETOURNER arg max sur x de N(x)
        meilleur = max(racine.get_enfants(), key=lambda enfant: enfant.get_N())
        return meilleur.get_coup()  # on retourne la case, pas le sommet

    # FONCTION monteCarloTreeSearch(position)
    def monte_carlo_tree_search(self, position: manicminelayers, joueur: int) -> tuple[int, int]:  # comme pour minMax, on précise aussi le joueur dont c'est le tour
        # arbre < sommet(position)
        arbre = sommet(position.copie(), joueur)
        debut = time.time()
        iterations = 0
        # TANT QUE (temps < tempsMax) ET (itérations < itérationsMax) FAIRE
        while (iterations < self._iterations_max and
               (self._temps_max is None or time.time() - debut < self._temps_max)):
            # sommetSélectionné < sélectionUCT(arbre)
            sommet_selectionne = self.selection_uct(arbre)
            # nouveauSommet < expansion(arbre, sommetSélectionné)
            nouveau_sommet = self.expansion(sommet_selectionne)
            # résultat < simulation(nouveauSommet)
            resultat = self.simulation(nouveau_sommet)
            # rétropropagation(arbre, nouveauSommet, résultat)
            self.retropropagation(nouveau_sommet, resultat)
            iterations += 1
        # RETOURNER meilleurCoup(arbre)
        return self.meilleur_coup(arbre)

    # méthode commune aux classes de joueurs
    def choisir_coup(self) -> tuple[int, int]:
        return self.monte_carlo_tree_search(self._jeu, self._joueur)
    def choisir_placement(self):
        """Placement initial aléatoire."""
        return random.randrange(self._jeu.get_m())
