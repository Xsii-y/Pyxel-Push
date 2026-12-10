# Pyxel Push

Un Sokoban en Python avec la bibliothèque Pyxel, réalisé dans le cadre du projet B1 de La Plateforme.

## Groupe

- Alexandre (Xsii-y)
- Vincent (Bhecil)
- Clément (Clement-Hatchikian-05)

## Description

Pyxel Push est une version du Sokoban, le jeu de réflexion créé par Hiroyuki Imabayashi en 1982. Vu de dessus, le joueur doit ranger toutes les caisses sur les cibles. Il ne peut pousser qu'une seule caisse à la fois, et jamais la tirer.

Le jeu comprend trois niveaux qui s'enchaînent, du plus simple au plus complexe, un compteur de coups, la possibilité de recommencer un niveau et un écran de fin.

## Installation et lancement

Prérequis : Python 3 installé.

1. Installer Pyxel :

   ```
   pip install pyxel
   ```

2. Se placer dans le dossier du projet (celui qui contient `sokoban.py` et les fichiers `niveau*.txt`). C'est important : les niveaux sont cherchés depuis le dossier où l'on lance Python.

3. Lancer le jeu :

   ```
   python sokoban.py
   ```

   Sous Windows, si `python` n'est pas reconnu, utiliser `py sokoban.py`.

## Commandes

| Touche | Action |
|---|---|
| Flèches (haut, bas, gauche, droite) | Déplacer le joueur / pousser une caisse |
| R | Recommencer le niveau (les coups repartent à zéro) |
| Entrée | Passer au niveau suivant, quand le niveau est terminé |
| Échap | Quitter le jeu |

Un déplacement réussi compte un coup. Un déplacement bloqué (mur, caisse bloquée) ne compte pas.

## Règles

- Le joueur ne traverse ni les murs ni les caisses.
- S'il avance vers une caisse, il la pousse d'une case, à condition que la case derrière soit libre.
- Un niveau est réussi quand toutes les cibles sont couvertes par une caisse.
- Une cible reste une cible, même quand quelque chose est posé dessus.

## Affichage

Le jeu est vu de dessus, en grille. Chaque case est une tuile de 16 × 16 pixels (constante `TILE`). La fenêtre fait 160 × 176 pixels : une bande d'interface de 16 pixels en haut, puis la grille.

L'interface affiche en permanence :
- le numéro du niveau en cours (par exemple `NIVEAU 1/3`),
- le nombre de coups,
- un rappel des commandes.

Chaque élément est reconnaissable :
- les murs sont en briques,
- le sol est en damier,
- la caisse est en bois,
- la caisse placée sur une cible est verte, donc visuellement différente d'une caisse non placée,
- les cibles sont des cercles,
- le joueur est un rond rose avec des yeux.

## Format des niveaux

Chaque niveau est un fichier texte : `niveau1.txt`, `niveau2.txt` et `niveau3.txt`. Ils utilisent le format standard de la communauté Sokoban :

| Caractère | Signification |
|---|---|
| `#` | Mur |
| (espace) | Sol |
| `.` | Cible |
| `$` | Caisse |
| `*` | Caisse sur une cible |
| `@` | Joueur |
| `+` | Joueur sur une cible |

Exemple :

```
#######
#     #
# @$. #
#     #
#######
```

Pour ajouter un niveau, il suffit de créer un nouveau fichier texte et d'ajouter son nom à la liste `levels` dans `sokoban.py`.

## Représentation interne

Chaque niveau est lu depuis son fichier texte, puis rangé dans une **liste de listes de caractères** : une liste de lignes, et chaque ligne est une liste de caractères. On accède à une case avec `grid[y][x]` (la ligne d'abord, la colonne ensuite).

Pourquoi une liste de listes :
- on peut **modifier une case** directement (une chaîne de caractères ne le permet pas), ce qui est nécessaire pour déplacer le joueur et pousser les caisses ;
- la structure garde le même aspect que le fichier texte, ce qui rend le code facile à relire.

Pourquoi un fichier par niveau : ajouter un niveau revient à ajouter un fichier, sans modifier le programme.

Les informations que le jeu doit retenir d'une image à l'autre sont rangées dans un dictionnaire `state` :

| Clé | Rôle |
|---|---|
| `"move"` | Nombre de coups du niveau en cours |
| `"completed"` | `True` quand le niveau est terminé |
| `"current_level"` | Indice du niveau en cours dans la liste `levels` |

## Architecture

Le jeu suit la boucle de Pyxel, qui appelle deux fonctions environ 30 fois par seconde :

- `update()` **décide** : elle lit le clavier, déplace le joueur, compte les coups, détecte la victoire et change de niveau. Elle n'affiche rien.
- `draw()` **affiche** : elle efface l'écran, puis redessine l'interface et la grille à partir de `state` et de `grid`. Elle ne modifie pas la logique.

Les fonctions principales :

| Fonction | Rôle |
|---|---|
| `load_level(path)` | Lit un fichier texte et renvoie la grille |
| `load_grid(lines)` | Transforme une liste de lignes en liste de listes |
| `get_player(grid)` | Trouve la position du joueur |
| `move(grid, x, y, dx, dy)` | Déplace le joueur, pousse une caisse si possible |
| `is_completed(grid)` | Renvoie `True` s'il ne reste aucune cible vide |
| `display_grid(grid)` | Dessine toute la grille |
| `draw_wall`, `draw_target`, `draw_crate`, `draw_crate_place`, `draw_player`, `draw_floor` | Dessinent un élément |

La conversion d'une case en pixels se fait uniquement au moment de dessiner : le reste du programme ne manipule que des cases.
