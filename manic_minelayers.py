class manicminelayers:
    def __init__(self, n = 10, m = 5, type_j1=None, type_j2=None, gui=False):
        self._n = n
        self._m = m
        self._plateau = [[0 for _ in range(n)] for _ in range(m)]
        self._joueurs = {
            1: self._creer_joueur(type_j1, 1),
            2: self._creer_joueur(type_j2, 2),
        }

### GETTERS
    def get_n(self):
        return self._n
    def get_m(self):
        return self._m
    def get_plateau(self) -> list[list[int]]:
        return self._plateau
    def get_joueur(self, numero: int):
        return self._joueurs[numero]
### SETTERS
    def set_n(self,newN):
        self._n = newN
    def set_m(self,newM):
        self._m = newM
    def set_plateau(self, plateau: list[list[int]]):
        self._plateau = plateau


    # Affichage du tableau
    def affichage(self): 
        for i in range(self._m):    
            print(str(i + 1) + " |", end=" ")     
            for j in range(self._n):    
                print(self._plateau[i][j], end=" ")
            print()  
        print("    ___________________")
        print("    1 2 3 4 5 6 7 8 9 10")

    # Placement initial des pions
    def placement_pion(self, posJ1, posJ2):
        self._plateau[posJ1][0] = 1
        self._plateau[posJ2][self._n - 1] = 2

    # Trouver un pion
    def trouver_pion(self, joueur):
        for i in range(self._m):
            for j in range(self._n):
                if self._plateau[i][j] == joueur:
                    return (i, j)
        return None
    # Retourne si le coup souhaité est possible
    def coup_autorise(self, ligne, colonne, joueur):
        if ligne < 0 or ligne >= self._m or colonne < 0 or colonne >= self._n:
            return False
        if self._plateau[ligne][colonne] != 0:
            return False
        l0, c0 = self.trouver_pion(joueur)
        if ligne == l0 + 2 or ligne == l0 - 2:
            if colonne == c0 + 1 or colonne == c0 - 1:
                return True
        if ligne == l0 + 1 or ligne == l0 - 1:
            if colonne == c0 + 2 or colonne == c0 - 2:
                return True
        return False

    # Déplacement des pions
    def jouer_coup(self, coup: tuple[int, int], joueur: int):
        ligne, colonne = coup
        l0, c0 = self.trouver_pion(joueur)
        
        if self.coup_autorise(ligne, colonne, joueur) == True:
            self._plateau[l0][c0] = 3  
            self._plateau[ligne][colonne] = joueur 
            return True
        return False

    # Return true si joueur n'a plus de coup (Pas trop sur sur)
    def est_bloque(self, joueur):
        for i in range(self._m):
            for j in range(self._n):
                if self.coup_autorise(i, j, joueur):
                    return False
        return True

    # Pour savoir si un coup est Ok
    def get_coups_legaux(self, joueur: int):
        coups = []
        for i in range(self._m):
            for j in range(self._n):
                if self.coup_autorise(i, j, joueur):
                    coups.append((i, j))
        return coups

    def _creer_joueur(self, type_joueur, numero, profondeur=4):
        if type_joueur is None:
             return None
        t = type_joueur.lower()
        if t == "stupidbot":
            from stupid_bot import stupidBot
            return stupidBot(self, numero)
        if t == "human":
            from human import human
            return human(self, numero)
        if t == "minmax":  
            from minmax import minMax   
            return minMax(self, numero, profondeur)
        if t == "mcts":
            from MCTS import mcts
            return mcts(self, numero)
        if t == "glouton":
            from glouton import glouton
            return glouton(self, numero)
        raise ValueError(f"Type de joueur inconnu : {type_joueur}")

    # Pour que MinMax train dessus
    def copie(self):
        c = manicminelayers(self._n, self._m, type_j1=None, type_j2=None, gui=False)
        c._plateau = [ligne[:] for ligne in self._plateau]
        return c

    # Savoir si la parti est fini
    def est_finale(self):
        bloque_j1 = self.est_bloque(1)
        bloque_j2 = self.est_bloque(2)
        if bloque_j1 and not bloque_j2:
            return True, 2 
        if bloque_j2 and not bloque_j1:
            return True, 1
        if bloque_j1 and bloque_j2:
            return True, 0 
        return False, 0

    # Lancer la partie
    def jouer_partie(self, affichage=True, dessiner=None):     
        if dessiner is not None:            
            dessiner(self)                                       
        pos_j1 = self._joueurs[1].choisir_placement() if self._joueurs[1] else 0
        pos_j2 = self._joueurs[2].choisir_placement() if self._joueurs[2] else self._m - 1
        self.placement_pion(pos_j1, pos_j2)

        joueur = 1
        while True:
            if affichage:
                print("==============================")
                self.affichage()
            if dessiner is not None:                             
                dessiner(self)                                   

            fini, gagnant = self.est_finale()
            if fini:
                if affichage:
                    if gagnant == 0:
                        print("\nMatch nul !")
                    else:
                        print(f"\nLe Joueur {gagnant} a gagné !")
                return gagnant

            coup = self._joueurs[joueur].choisir_coup()
            if coup is None:
                joueur = 3 - joueur
                continue

            if self.jouer_coup(coup, joueur):
                joueur = 3 - joueur