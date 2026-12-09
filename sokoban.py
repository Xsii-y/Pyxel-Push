level_lines = [
    "###################",
    "#                 #",
    "#                 #",
    "#     @           #",
    "#        .        #",
    "#   $             #",
    "#                 #",
    "###################",
]


# charge la Map depuis une liste de ligne vers la grille
def load_grid(lines):
    grid = []  # liste vide
    for line in lines:  # Pour chaque ligne de lignes du fichier
        row = []  # liste row vide
        for char in line:  # Pour chaque characters des lignes
            row.append(char)  # ajout des charactere a la liste "row"
        grid.append(row)  # ajout de row dans grid

    return grid


# afficher la grille
def display_grid(grid):
    for line in grid:  # Pour chaque ligne dans la grille
        print("".join(line))  # afficher les lignes sans les crochet et virgule


def get_dir(input):
    dir = (None, None)
    match input:
        case "z":
            dir = (0, -1)
        case "s":
            dir = (0, 1)
        case "q":
            dir = (-1, 0)
        case "d":
            dir = (1, 0)

    return dir
