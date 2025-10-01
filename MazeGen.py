import pygame 

pygame.init()
screen = pygame.display.set_mode((800, 800))
clock = pygame.time.Clock()
running = True

def maze_creation(rows = 20, cols = 20):
    # 0 = wall, 1 = path, 2 = start, 3 = end
    maze = [[0 for _ in range(cols)] for _ in range(rows)]

    import random
    stack = []
    # Start at a random odd cell
    start_row = random.randrange(1, rows, 2)
    start_col = random.randrange(1, cols, 2)
    maze[start_row][start_col] = 1
    stack.append((start_row, start_col))

    directions = [(-2, 0), (2, 0), (0, -2), (0, 2)]

    while stack:
        r, c = stack[-1]
        neighbors = []
        for dr, dc in directions:
            nr, nc = r + dr, c + dc
            if 0 < nr < rows and 0 < nc < cols and maze[nr][nc] == 0:
                neighbors.append((nr, nc, dr, dc))
        if neighbors:
            nr, nc, dr, dc = random.choice(neighbors)
            maze[r + dr // 2][c + dc // 2] = 1  # Remove wall
            maze[nr][nc] = 1
            stack.append((nr, nc))
        else:
            stack.pop()

    # Set start and end points
    mid_col = cols // 2
    maze[0][mid_col] = 2  # Start at top center
    maze[rows - 1][mid_col] = 3  # End at bottom center
    # Ensure the cells below/above are open
    if rows > 2:
        maze[1][mid_col] = 1
        maze[rows - 2][mid_col] = 1
    return maze

def display_maze(array):
    rows = len(array)
    cols = len(array[0])
    cell_size = screen.get_width() // cols
    for r in range(rows):
        for c in range(cols):
            if array[r][c] == 0:
                color = (0, 0, 0)  # Wall
            elif array[r][c] == 1:
                color = (255, 255, 255)  # Path
            elif array[r][c] == 2:
                color = (0, 255, 0)  # Start (green)
            elif array[r][c] == 3:
                color = (255, 0, 0)  # End (red)
            pygame.draw.rect(screen, color, (c * cell_size, r * cell_size, cell_size, cell_size))
    # Draw outline
    pygame.draw.rect(screen, (0, 0, 0), screen.get_rect(), 2)
    pygame.display.flip()


# Generate the maze once
maze = maze_creation(21, 21)  # Use odd numbers for better maze

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill((255, 255, 255))
    display_maze(maze)
    clock.tick(60)

pygame.quit()

