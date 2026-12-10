from importlib.resources import path

import pyxel

TILE = 16

state = {
    "move": 0



}

level_lines = [
    "##########",
    "#    #   #",
    "#  @     #",
    "#       ##",
    "#   $    #",
    "#   ###  #",
    "##    .  #",
    "#   #    #",
    "#   #    #",
    "##########",
]


def load_level(path):
    with open(path, "r", encoding="utf-8") as f:
        lines = f.readlines()
        print(repr(lines[0]))
    return load_grid(lines)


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
    for y in range(len(grid)):
        line = grid[y]
        for x in range(len(line)):
            char = line[x]
            if char == "#":
                draw_wall(x, y)
            elif char == ".":
                draw_target(x, y)
            elif char == "$":
                draw_crate(x, y)
            elif char == "@":
                draw_player(x, y)
            elif char == "*":
                draw_crate_place(x, y)
            elif char == "+":
                draw_target(x, y)
                draw_player(x, y)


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


def draw_wall(x, y):
    pyxel.rect(x * TILE, 16 + y * TILE, TILE, TILE, pyxel.COLOR_ORANGE)


def draw_target(x, y):
    pyxel.circb(x * TILE + 8, 16 + y * TILE + 8, 5, pyxel.COLOR_LIME)


def draw_crate(x, y):
    pyxel.rect(x * TILE + 2, 16 + y * TILE + 2, 12, 12, pyxel.COLOR_WHITE)


def draw_crate_place(x, y):
    pyxel.rect(x * TILE + 2, 16 + y * TILE + 2, 12, 12, pyxel.COLOR_GREEN)


def draw_player(x, y):
    pyxel.circ(x * TILE + 8, 16 + y * TILE + 8, 6, pyxel.COLOR_PINK)


def get_player(grid):
    for y in range(len(grid)):
        line = grid[y]
        for x in range(len(line)):
            if line[x] == "@":
                return (x, y)


def update():
    global player_x
    global player_y

    if pyxel.btnp(pyxel.KEY_UP):
        player_x, player_y = move(grid, player_x, player_y, 0, -1)

    elif pyxel.btnp(pyxel.KEY_DOWN):
        player_x, player_y = move(grid, player_x, player_y, 0, 1)

    elif pyxel.btnp(pyxel.KEY_LEFT):
        player_x, player_y = move(grid, player_x, player_y, -1, 0)

    elif pyxel.btnp(pyxel.KEY_RIGHT):
        player_x, player_y = move(grid, player_x, player_y, 1, 0)


def draw():
    pyxel.cls(pyxel.COLOR_DARK_BLUE)
    pyxel.text(100, 6, str(state["move"]), pyxel.COLOR_YELLOW)
    pyxel.text(4, 6, "NIVEAU 1/3", pyxel.COLOR_WHITE)
    display_grid(grid)


# === main ===
grid = load_grid(level_lines)
player_x, player_y = get_player(grid)

pyxel.init(160, 176)
pyxel.run(update, draw)