import pyxel

TILE = 16

levels = ["niveau1.txt", "niveau2.txt", "niveau3.txt"]

state = {
    "move": 0,
    "completed": False,
    "current_level": 0


}


def load_level(path):
    with open(path, "r", encoding="utf-8") as f:
        lines = []
        for line in f:
            lines.append(line.rstrip("\n"))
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
            # Dessine toujours le sol en premier
            draw_floor(x, y)
            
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

def draw_floor(x, y):
    px, py = x * TILE, 16 + y * TILE
    # Effet damier subtil
    color = pyxel.COLOR_NAVY if (x + y) % 2 == 0 else pyxel.COLOR_DARK_BLUE
    pyxel.rect(px, py, TILE, TILE, color)
    # Petit point décoratif au centre de la dalle
    pyxel.pset(px + 8, py + 8, pyxel.COLOR_PURPLE)

def draw_wall(x, y):
    px, py = x * TILE, 16 + y * TILE
    # Base de la brique
    pyxel.rect(px, py, TILE, TILE, pyxel.COLOR_ORANGE)
    # Reflet haut et gauche (3D)
    pyxel.line(px, py, px + TILE - 1, py, pyxel.COLOR_YELLOW)
    pyxel.line(px, py, px, py + TILE - 1, pyxel.COLOR_YELLOW)
    # Ombre bas et droite
    pyxel.line(px, py + TILE - 1, px + TILE - 1, py + TILE - 1, pyxel.COLOR_RED)
    pyxel.line(px + TILE - 1, py, px + TILE - 1, py + TILE - 1, pyxel.COLOR_RED)
    # Joints de briques
    pyxel.line(px + 1, py + 7, px + TILE - 2, py + 7, pyxel.COLOR_BROWN)
    pyxel.line(px + 7, py + 1, px + 7, py + 7, pyxel.COLOR_BROWN)
    pyxel.line(px + 12, py + 8, px + 12, py + TILE - 2, pyxel.COLOR_BROWN)


def draw_target(x, y):
    cx, cy = x * TILE + 8, 16 + y * TILE + 8
    pyxel.circb(cx, cy, 6, pyxel.COLOR_CYAN)
    pyxel.circb(cx, cy, 4, pyxel.COLOR_LIME)
    pyxel.circ(cx, cy, 1, pyxel.COLOR_WHITE)


def draw_crate(x, y):
    px, py = x * TILE + 2, 16 + y * TILE + 2
    # Cadre bois foncé
    pyxel.rect(px, py, 12, 12, pyxel.COLOR_BROWN)
    # Intérieur bois clair
    pyxel.rect(px + 1, py + 1, 10, 10, pyxel.COLOR_PEACH)
    # Traverse diagonale + bordure
    pyxel.rectb(px + 2, py + 2, 8, 8, pyxel.COLOR_ORANGE)
    pyxel.line(px + 2, py + 2, px + 9, py + 9, pyxel.COLOR_ORANGE)
    pyxel.line(px + 9, py + 2, px + 2, py + 9, pyxel.COLOR_ORANGE)


def draw_crate_place(x, y):
    pyxel.rect(x * TILE + 2, 16 + y * TILE + 2, 12, 12, pyxel.COLOR_GREEN)


def draw_player(x, y):
    cx, cy = x * TILE + 8, 16 + y * TILE + 8
    # Contour
    pyxel.circ(cx, cy, 6, pyxel.COLOR_RED)
    # Corps principal
    pyxel.circ(cx, cy, 5, pyxel.COLOR_PINK)
    # Yeux
    pyxel.pset(cx - 2, cy - 1, pyxel.COLOR_BLACK)
    pyxel.pset(cx + 2, cy - 1, pyxel.COLOR_BLACK)


def get_player(grid):
    for y in range(len(grid)):
        line = grid[y]
        for x in range(len(line)):
            if line[x] == "@":
                return (x, y)


def is_completed(grid):
    for y in range(len(grid)):
        line = grid[y]
        for x in range(len(line)):
            if line[x] == "." or line[x] == "+":
                return False
    return True

        
def update():
    global player_x
    global player_y
    global grid
    old_x = player_x
    old_y = player_y

    if pyxel.btnp(pyxel.KEY_UP):
        player_x, player_y = move(grid, player_x, player_y, 0, -1)

    elif pyxel.btnp(pyxel.KEY_DOWN):
        player_x, player_y = move(grid, player_x, player_y, 0, 1)

    elif pyxel.btnp(pyxel.KEY_LEFT):
        player_x, player_y = move(grid, player_x, player_y, -1, 0)

    elif pyxel.btnp(pyxel.KEY_RIGHT):
        player_x, player_y = move(grid, player_x, player_y, 1, 0)

    if old_x != player_x or old_y != player_y:
        state["move"] += 1

    if is_completed(grid):
        state["completed"] = True

    if pyxel.btnp(pyxel.KEY_R):
        grid = load_level(levels[state["current_level"]])
        player_x, player_y = get_player(grid)
        state["move"] = 0
        state["completed"] = False

    if pyxel.btnp(pyxel.KEY_RETURN) and state["completed"]:
        if state["current_level"] < len(levels) - 1:
            state["current_level"] += 1
            grid = load_level(levels[state["current_level"]])
            player_x, player_y = get_player(grid)
            state["move"] = 0
            state["completed"] = False


def draw():
    pyxel.cls(pyxel.COLOR_BLACK)
    # Bandeau supérieur (HUD)
    pyxel.rect(0, 0, 160, 15, pyxel.COLOR_BLACK)
    pyxel.line(0, 15, 160, 15, pyxel.COLOR_CYAN)
    pyxel.text(50, 6, str(state["move"]), pyxel.COLOR_YELLOW)
    pyxel.text(4, 6, f"NIVEAU {state['current_level'] + 1}/3", pyxel.COLOR_WHITE)
    pyxel.text(60, 6, "R:reset Esc:quit ENT:next", pyxel.COLOR_WHITE)
    display_grid(grid)
    if state["completed"]:
        pyxel.text(50, 80, "NIVEAU TERMINE !", pyxel.COLOR_YELLOW)
        pyxel.text(20, 90, "Appuyez sur R pour recommencer", pyxel.COLOR_YELLOW)
    if state["current_level"] == len(levels) - 1 and state["completed"]:
        pyxel.text(20, 100, "Vous avez terminé tous les niveaux !", pyxel.COLOR_YELLOW)    


# === main ===
grid = load_level(levels[state["current_level"]])
player_x, player_y = get_player(grid)

pyxel.init(160, 176, title="Sokoban")
pyxel.run(update, draw)