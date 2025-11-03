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

def display_maze(array, solution_path=None, visited=None, current=None):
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
    # Draw visited cells
    if visited:
        for (r, c) in visited:
            pygame.draw.rect(screen, (200, 200, 0), (c * cell_size + cell_size//4, r * cell_size + cell_size//4, cell_size//2, cell_size//2))
    # Draw solution path if provided
    if solution_path:
        for (r, c) in solution_path:
            pygame.draw.rect(screen, (0, 0, 255), (c * cell_size + cell_size//4, r * cell_size + cell_size//4, cell_size//2, cell_size//2))
    # Draw current cell
    if current:
        r, c = current
        pygame.draw.rect(screen, (255, 0, 255), (c * cell_size + cell_size//4, r * cell_size + cell_size//4, cell_size//2, cell_size//2))
    # Draw outline
    pygame.draw.rect(screen, (0, 0, 0), screen.get_rect(), 2)
    pygame.display.flip()


# Animated DFS maze solver 
def solve_maze_dfs_animated(maze):
    rows, cols = len(maze), len(maze[0])
    # Find start and end
    for c in range(cols):
        if maze[0][c] == 2:
            start = (0, c)
            break
    for c in range(cols):
        if maze[rows-1][c] == 3:
            end = (rows-1, c)
            break
    stack = [(start, [start])]
    visited = set()
    current = None
    while stack:
        (r, c), path = stack.pop()
        current = (r, c)
        if (r, c) == end:
            yield path, visited, current, True
            return
        visited.add((r, c))
        yield path, visited, current, False
        for dr, dc in [(-1,0),(1,0),(0,-1),(0,1)]:
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and maze[nr][nc] in (1,2,3) and (nr, nc) not in visited:
                stack.append(((nr, nc), path + [(nr, nc)]))
    yield None, visited, current, True


# Generate the maze once
maze = maze_creation(21, 21)  # Use odd numbers for better maze

# Animate the DFS solver
solver = solve_maze_dfs_animated(maze)
solution = None
visited = set()
current = None
solved = False

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    if not solved:
        try:
            solution, visited, current, solved = next(solver)
            pygame.time.delay(500)  # Add a delay in milliseconds
        except StopIteration:
            solved = True

    screen.fill((255, 255, 255))
    display_maze(maze, solution if solved else None, visited, current)
    clock.tick(60)

pygame.quit()

