import pyxel

TILE = 16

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


def draw_wall(col, row):
    pyxel.rect(x=col * TILE, y=48 + row * TILE, w=TILE, h=TILE, col=pyxel.COLOR_LIME)


def draw_cases(char, col, row):
    x_pixel = col * TILE
    y_pixel = 48 + row * TILE
    pyxel.text(x_pixel, y_pixel, char, pyxel.COLOR_ORANGE)


def draw_grid(grid):
    for row in range(len(grid)):
        for col in range(len(grid[row])):
            char = grid[row][col]
            draw_cases(char, col, row)


def update():
    pass


def draw():
    pyxel.cls(pyxel.COLOR_CYAN)
    pyxel.text(4, 6, "NIVEAU 1/3", pyxel.COLOR_WHITE)
    draw_wall(3, 1)


# === main ===
player_x = 6
player_y = 3
grid = load_grid(level_lines)

pyxel.init(320, 176)
pyxel.run(update, draw)
