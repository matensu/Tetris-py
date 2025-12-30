import pygame
import random

# ---------------- CONFIG ----------------
WIDTH, HEIGHT = 300, 600
BLOCK_SIZE = 30
COLS, ROWS = 10, 20

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Tetris Simple")
clock = pygame.time.Clock()

# ---------------- COULEURS ----------------
BLACK = (0, 0, 0)
GRAY = (50, 50, 50)
COLORS = [
    (0, 255, 255),  # I
    (0, 0, 255),    # J
    (255, 165, 0),  # L
    (255, 255, 0),  # O
    (0, 255, 0),    # S
    (128, 0, 128),  # T
    (255, 0, 0)     # Z
]

# ---------------- PIÈCES ----------------
SHAPES = [
    [[1, 1, 1, 1]],

    [[1, 0, 0],
     [1, 1, 1]],

    [[0, 0, 1],
     [1, 1, 1]],

    [[1, 1],
     [1, 1]],

    [[0, 1, 1],
     [1, 1, 0]],

    [[0, 1, 0],
     [1, 1, 1]],

    [[1, 1, 0],
     [0, 1, 1]]
]

# ---------------- FONCTIONS ----------------
def create_grid():
    return [[0 for _ in range(COLS)] for _ in range(ROWS)]

def new_piece():
    shape = random.choice(SHAPES)
    color = COLORS[SHAPES.index(shape)]
    return shape, color, [COLS // 2 - len(shape[0]) // 2, 0]

def rotate(shape):
    return list(zip(*shape[::-1]))

def collision(grid, shape, pos):
    for y, row in enumerate(shape):
        for x, cell in enumerate(row):
            if cell:
                nx = pos[0] + x
                ny = pos[1] + y
                if nx < 0 or nx >= COLS or ny >= ROWS:
                    return True
                if ny >= 0 and grid[ny][nx]:
                    return True
    return False

def lock_piece(grid, shape, pos, color):
    for y, row in enumerate(shape):
        for x, cell in enumerate(row):
            if cell:
                grid[pos[1] + y][pos[0] + x] = color

def clear_lines(grid):
    new_grid = [row for row in grid if 0 in row]
    lines = ROWS - len(new_grid)
    for _ in range(lines):
        new_grid.insert(0, [0 for _ in range(COLS)])
    return new_grid

def draw_grid(grid):
    for y in range(ROWS):
        for x in range(COLS):
            rect = pygame.Rect(x * BLOCK_SIZE, y * BLOCK_SIZE, BLOCK_SIZE, BLOCK_SIZE)
            pygame.draw.rect(screen, GRAY, rect, 1)
            if grid[y][x]:
                pygame.draw.rect(screen, grid[y][x], rect)

def draw_piece(shape, pos, color):
    for y, row in enumerate(shape):
        for x, cell in enumerate(row):
            if cell:
                rect = pygame.Rect(
                    (pos[0] + x) * BLOCK_SIZE,
                    (pos[1] + y) * BLOCK_SIZE,
                    BLOCK_SIZE, BLOCK_SIZE
                )
                pygame.draw.rect(screen, color, rect)

# ---------------- JEU ----------------
grid = create_grid()
shape, color, pos = new_piece()
fall_time = 0
fall_speed = 500  # ms

running = True
while running:
    screen.fill(BLACK)
    fall_time += clock.get_rawtime()
    clock.tick()

    if fall_time > fall_speed:
        fall_time = 0
        pos[1] += 1
        if collision(grid, shape, pos):
            pos[1] -= 1
            lock_piece(grid, shape, pos, color)
            grid = clear_lines(grid)
            shape, color, pos = new_piece()
            if collision(grid, shape, pos):
                running = False

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT:
                pos[0] -= 1
                if collision(grid, shape, pos):
                    pos[0] += 1
            if event.key == pygame.K_RIGHT:
                pos[0] += 1
                if collision(grid, shape, pos):
                    pos[0] -= 1
            if event.key == pygame.K_DOWN:
                pos[1] += 1
                if collision(grid, shape, pos):
                    pos[1] -= 1
            if event.key == pygame.K_UP:
                rotated = rotate(shape)
                if not collision(grid, rotated, pos):
                    shape = rotated

    draw_grid(grid)
    draw_piece(shape, pos, color)
    pygame.display.update()

pygame.quit()
