import pyxel


def update():
    pass


TILE = 16 
def draw_wall(col, row):
    pyxel.rect(x = col * TILE, y = 48 + row * TILE, w = TILE, h = TILE, col = pyxel.COLOR_LIME)


def draw_cases(char, col, row):
    x_pixel = col * TILE
    y_pixel = 48 + row * TILE
    pyxel.text(x_pixel, y_pixel, char, pyxel.COLOR_ORANGE )


def draw_grid(grid):
    for row in range(len(grid)):
        for col in range(len(grid[row])):
            char = grid [row][col]
            draw_cases(char, col, row)


def draw():
    pyxel.cls(pyxel.COLOR_CYAN)
    pyxel.text( 4, 6, "NIVEAU 1/3", pyxel.COLOR_WHITE)
    draw_wall(3, 1)




pyxel.init(320, 176)
pyxel.run(update, draw)

level_lines = [
        "####################",
        "#                  #",
        "#                  #",
        "#       @          #",
        "#          .       #",
        "#    $             #",
        "#                  #",
        "####################",
    ]


# charge la Map depuis une liste de ligne vers la grille
def load_grid(lines):
    grid = [] #liste vide
    for line in lines: # Pour chaque ligne de lignes du fichier
        row = [] #liste row vide
        for char in line: # Pour chaque characters des lignes
            row.append(char)  # ajout des charactere a la liste "row"
        grid.append(row) # ajout de row dans grid 

    return grid 


#afficher la grille
def display_grid(grid):
    for line in grid: #Pour chaque ligne dans la grille
        print("".join(line)) #afficher les lignes sans les crochet et virgule




            