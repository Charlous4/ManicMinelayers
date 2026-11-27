from manic_minelayers import manicminelayers
import math
class sommet:
    # FONCTION sommet(position)
    # transforme la position de jeu en un sommet d'un arbre de recherche
    # ce sommet comportera des liens vers son parent et ses éventuels enfants
    # ainsi que les statistiques U et N et le joueur dont c'est le tour
    # (grâce à ces liens, la racine modélise à elle seule toute l'arborescence)
    def __init__(self, position: manicminelayers, joueur: int, parent: "sommet | None" = None, coup: tuple[int, int] | None = None):
        self._position = position    # état du jeu (objet manicminelayers)
        self._joueur = joueur        # joueur dont c'est le tour dans cette position
        self._parent = parent        # None pour la racine de l'arborescence
        self._coup = coup            # case jouée depuis le parent pour arriver ici (None pour la racine)
        self._enfants = []           # enfants traités, i.e. déjà ajoutés à l'arbre
        self._N = 0                  # N(x) : nombre de visites du sommet
        self._U = 0                  # U(x) : nombre de victoires pour le joueur venant de jouer
        # coups dont l'enfant n'est pas encore traité (ajout non prévu dans le cours,
        # il permet de savoir simplement si le sommet est complètement déployé)
        self._coups_non_traites = position.get_coups_legaux(joueur)
        #  position sommet change plus > on teste si elle est finale
        self._finale, self._gagnant = position.est_finale()

    # getters
    def get_position(self) -> manicminelayers:
        return self._position

    def get_joueur(self) -> int:
        return self._joueur

    # joueur venant de jouer : c'est de son point de vue que U(x) est compté
    # (sommets gris = après un coup de l'adversaire, blancs = après un coup de l'IA)
    def get_joueur_precedent(self) -> int:
        return 3 - self._joueur

    def get_parent(self) -> "sommet | None":
        return self._parent

    def get_coup(self) -> tuple[int, int] | None:
        return self._coup

    def get_enfants(self) -> list["sommet"]:
        return self._enfants

    def get_N(self) -> int:
        return self._N

    def get_U(self) -> int:
        return self._U

    def get_coups_non_traites(self) -> list[tuple[int, int]]:
        return self._coups_non_traites

    def est_finale(self) -> bool:
        return self._finale

    def get_gagnant(self) -> int:
        return self._gagnant

    # un sommet est complètement déployé si tous ses enfants ont été traités
    def est_completement_deploye(self) -> bool:
        return len(self._coups_non_traites) == 0

    # mise à jour des statistiques (utilisée par la rétropropagation)
    def mettre_a_jour(self, resultat: int):
        # N(sommet) < N(sommet) + 1
        self._N += 1
        # SI résultat est une victoire pour le joueur correspondant au sommet ALORS
        #     U(sommet) < U(sommet) + 1
        if resultat == self.get_joueur_precedent():  # match nul (0) : U inchangé
            self._U += 1

    # ajoute comme enfant du sommet la position obtenue en jouant coup
    def ajouter_enfant(self, coup: tuple[int, int]) -> "sommet":
        self._coups_non_traites.remove(coup)
        position_nouvelle = self._position.copie()  # équivalent de joueCoup : la position du parent n'est pas modifiée
        position_nouvelle.jouer_coup(coup, self._joueur)
        enfant = sommet(position_nouvelle, 3 - self._joueur, self, coup)  # c'est ensuite à l'adversaire de jouer
        self._enfants.append(enfant)
        return enfant

    # UCB1(x) = U(x)/N(x) + C × sqrt(log(N(Parent(x))) / N(x))
    def ucb1(self, temperature: float) -> float:
        if self._N == 0:
            return math.inf
        exploitation = self._U / self._N
        exploration = temperature * math.sqrt(math.log(self._parent.get_N()) / self._N)
        return exploitation + exploration