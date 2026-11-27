# 3AINT
Mini-projet 3AINT PGE 3

## Utilisation :

### Jouer une partie lambda (sans GUI) :
Dans main.py, choisissez le type que vous voulez parmi human (vous), stupidbot, mcts, minmax, glouton.
```py
jeu = manicminelayers(type_j1="{Type 1}", type_j2="{Type 2}")
```
Enregistrer et lancer :
```bash
python main.py
```

### Faire jouer des IA pour des stats (nombre de parties facultatif, 10 par défaut) :
```bash
python concours.py [algo1] [algo2] [nb de parties]
```
### Faire une partie en GUI :
Nécessite pygame d'installé.
```bash
pip install pygame
```
Puis, dans GUI.py, choisissez le type que vous voulez à la ligne :
```py 
jeu = manicminelayers(type_j1="mcts", type_j2="minmax")
```
Enregistrer et lancer :
```bash
python GUI.py
```
