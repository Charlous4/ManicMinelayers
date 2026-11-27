from manic_minelayers import manicminelayers

if __name__ == "__main__":
    # Choisir entre mcts minmax human, stupidbot et glouton
    jeu = manicminelayers(type_j1="minmax", type_j2="glouton")
    jeu.jouer_partie()