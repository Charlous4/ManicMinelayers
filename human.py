from manic_minelayers import manicminelayers

class human:
    def __init__(self, jeu: manicminelayers, joueur: int):
        self._jeu = jeu
        self._joueur = joueur
        self._clic = None

    # Prise en charge de la souris par Pygame
    def set_clic(self, fonction):
        self._clic = fonction
    
     # Demande la ligne initial
    def choisir_placement(self):
        if self._clic is not None:
            colonne_depart = 0 if self._joueur == 1 else self._jeu.get_n() - 1
            while True:
                ligne, colonne = self._clic()
                if colonne == colonne_depart:
                    return ligne
        m = self._jeu.get_m()
        col = 1 if self._joueur == 1 else self._jeu.get_n()
        while True:
            try:
                ligne = int(input(f"Joueur {self._joueur}, choisissez votre ligne de départ sur la colonne {col} (1 à {m}) : ")) - 1
                if 0 <= ligne < m:
                    return ligne
            except ValueError:
                pass
            print(f"Ligne invalide. Entrez un nombre entre 1 et {m}.")

    # Choix de la destination
    def choisir_coup(self):
        if self._clic is not None:
            while True:
                l, c = self._clic()
                if self._jeu.coup_autorise(l, c, self._joueur):
                    return (l, c)
        while True:
            try:
                saisie = input(f"Joueur {self._joueur}, entrez votre coup (ligne colonne) : ").split()
                l, c = int(saisie[0]) - 1, int(saisie[1]) - 1
                if self._jeu.coup_autorise(l, c, self._joueur):
                    return (l, c)
                else:
                    print("Coup non autorisé (déplacement de cavalier uniquement vers une case vide).")
            except (ValueError, IndexError):
                print("Format invalide. Exemple : '2 3' pour ligne 2, colonne 3.")