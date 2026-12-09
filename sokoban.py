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
    dir = (0, 0)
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


# déplace le player dans la direction dir
def move(grid, x, y, dx, dy):

    # on calcule les coordonées de la destination
    target_x = x + dx
    target_y = y + dy

    # on regarde la destination
    match grid[target_y][target_x]:
        # si c'est un espace vide
        case " ":
            grid[target_y][target_x] = "@"
            if grid[y][x] == "@":
                grid[y][x] = " "
            elif grid[y][x] == "+":
                grid[y][x] = "."
            x, y = target_x, target_y

        # si c'est une cible
        case ".":
            grid[target_y][target_x] = "+"
            if grid[y][x] == "@":
                grid[y][x] = " "
            elif grid[y][x] == "+":
                grid[y][x] = "."
            x, y = target_x, target_y

        # si c'est une caisse
        case "$":
            if grid[target_y + dy][target_x + dx] == " ":
                grid[target_y + dy][target_x + dx] = "$"
                grid[target_y][target_x] = "@"
                if grid[y][x] == "@":
                    grid[y][x] = " "
                elif grid[y][x] == "+":
                    grid[y][x] = "."
                x, y = target_x, target_y
            elif grid[target_y + dy][target_x + dx] == ".":
                grid[target_y + dy][target_x + dx] = "*"
                grid[target_y][target_x] = "@"
                if grid[y][x] == "@":
                    grid[y][x] = " "
                elif grid[y][x] == "+":
                    grid[y][x] = "."
                x, y = target_x, target_y

    return x, y


# === main ===
player_x = 6
player_y = 3

grid = load_grid(level_lines)
while True:
    display_grid(grid)
    dx, dy = get_dir(input("> "))
    player_x, player_y = move(grid, player_x, player_y, dx, dy)
