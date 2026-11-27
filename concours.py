import sys

from manic_minelayers import manicminelayers

#principe d'encapsulation: _ devant une var signifie qu'elle est priévé et ne peut pas sortir de sa classe

class concours:
    def __init__(self, type_a: str, type_b: str, nb_parties: int = 10):
        self._type_a = type_a.lower()
        self._type_b = type_b.lower()
        self._nb_parties = nb_parties
        # victoires de a, de b et matchs nuls : debut artie a 0 
        self._resultats = {"a": {"a": 0, "b": 0, "nul": 0},
                           "b": {"a": 0, "b": 0, "nul": 0}}

    # getters
    def get_victoires_a(self) -> int:
        return self._resultats["a"]["a"] + self._resultats["b"]["a"]

    def get_victoires_b(self) -> int:
        return self._resultats["a"]["b"] + self._resultats["b"]["b"]

    def get_nuls(self) -> int:
        return self._resultats["a"]["nul"] + self._resultats["b"]["nul"]

    # victoire de l'algo qui commence en premier
    def get_victoires_premier(self) -> int:
        return self._resultats["a"]["a"] + self._resultats["b"]["b"]

    # idem mais second
    def get_victoires_second(self) -> int:
        return self._resultats["a"]["b"] + self._resultats["b"]["a"]

    # principe de swipe: si seconde partie et a on prend b, et inversement pour faire juer les 2 algo 
    def lancer(self, affichage: bool = True):
        for i in range(self._nb_parties):
            a_commence = i % 2 == 0
            if a_commence:
                jeu = manicminelayers(type_j1=self._type_a, type_j2=self._type_b)
            else:
                jeu = manicminelayers(type_j1=self._type_b, type_j2=self._type_a)
            gagnant = jeu.jouer_partie(affichage=False)
            premier = "a" if a_commence else "b"
            if gagnant == 0:
                cle = "nul"
                resultat = "match nul"
            else:
                # le joueur 1 est a si a commence, b sinon
                cle = "a" if (gagnant == 1) == a_commence else "b"
                resultat = f"victoire de {self._nom(cle)}"
            self._resultats[premier][cle] += 1
            if affichage:
                print(f"partie {i + 1:>3}/{self._nb_parties} ({self._nom(premier)} commence): {resultat}")

    # nom du type correspondant à la clé "a" ou "b"
    # c numéroté si y'a deux algo au même nom exemple mcts mcts
    def _nom(self, cle: str) -> str:
        nom = self._type_a if cle == "a" else self._type_b
        if self._type_a == self._type_b:
            nom += "#1" if cle == "a" else "#2"
        return nom

    # partie affichage tableau
    # :>12 = pour aligner le texte (12) caractères à droite, idem pour 22
    def afficher_statistiques(self):
        print(f"{self._type_a} contre {self._type_b} sur {self._nb_parties} parties")
        print(f"{'':>22} {self._nom('a'):>12} {self._nom('b'):>12} {'nuls':>12}")
        print(f"{'total':>22} {self.get_victoires_a():>12} {self.get_victoires_b():>12} {self.get_nuls():>12}")
        for premier in ("a", "b"):
            r = self._resultats[premier]
            print(f"{self._nom(premier) + ' commence':>22} {r['a']:>12} {r['b']:>12} {r['nul']:>12}")
        print(f"\nvictoires du joueur qui commence: {self.get_victoires_premier()}")
        print(f"victoires du joueur qui joue en second: {self.get_victoires_second()}")


if __name__ == "__main__":
    # types possibles: mcts, minmax, stupidbot
    # utilisation exemple: python concours.py minmax mcts 10 (10 étant le nb de parties que l'algo va faire)
    nb = int(sys.argv[3]) if len(sys.argv) > 3 else 10
    c = concours(sys.argv[1], sys.argv[2], nb)
    c.lancer()
    c.afficher_statistiques()