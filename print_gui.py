import pygame
import numpy as np
import os
import time
from algorithms import (
    bfs_solve, dfs_solve, dijkstra_solve, astar_solve,
    find_start_end, compare_algorithms
)

# CHANGE - YOU CAN CHANGE THIS!!!!
SHOW = True
MAZE_FOLDER = 'mazes'
MAZE_FILE = 'mazes/maze0_dim42.txt'
MAX_WINDOW_SIZE = 800  # Maximum window dimension

# Load maze and get dimensions
array = np.loadtxt(MAZE_FILE, dtype=int)
ROWS, COLS = array.shape

# Calculate cell size based on maze dimensions to fit within max window size
max_dimension = max(ROWS, COLS)
W = min(MAX_WINDOW_SIZE // max_dimension, 20)  # Cell size, max 20 pixels
W = max(W, 3)  # Minimum 3 pixels per cell

# COLOR CONSTANTS - Easy to manage and modify
class Colors:
    # Main maze colors
    WALL = (0, 255, 0)         # Green for walls (1 in maze array)
    PATH = (0, 0, 0)           # Black for empty paths (0 in maze array)
    SOLUTION = (0, 0, 255)     # Blue for solution path
    
    # Algorithm visualization colors
    START = (255, 255, 255)    # White for start point
    END = (255, 255, 0)        # Yellow for end point
    VISITED = (255, 0, 0)      # Red for visited cells
    FRONTIER = (255, 165, 0)   # Orange for frontier/current exploration
    CURRENT = (255, 0, 255)    # Magenta for current cell being processed
    BACKGROUND = (128, 128, 128)  # Gray background
    
    # Alternative color schemes (uncomment to use)
    # WALL = (139, 69, 19)      # Brown walls
    # PATH = (245, 245, 220)    # Beige paths

WIDTH, HEIGHT = COLS * W, ROWS * W

pygame.init()
if SHOW:
    SCREEN = pygame.display.set_mode((WIDTH, HEIGHT))
else:
    SCREEN = pygame.Surface((WIDTH, HEIGHT))
pygame.display.set_caption(f'Maze Viewer - {os.path.basename(MAZE_FILE)} ({ROWS}x{COLS})')

def draw_maze(solution_path=None, visited=None, frontier=None, current=None, start=None, end=None):
    """Draw the maze using color-filled squares with algorithm visualization
    
    Args:
        solution_path: List of (row, col) tuples representing the solution path
        visited: Set of (row, col) tuples representing visited cells
        frontier: Set of (row, col) tuples representing frontier cells
        current: (row, col) tuple representing current cell being processed
        start: (row, col) tuple representing start position
        end: (row, col) tuple representing end position
    """
    SCREEN.fill(Colors.BACKGROUND)  # Fill with background color
    
    for i in range(ROWS):
        for j in range(COLS):
            x = j * W
            y = i * W
            
            # Create rectangle for this cell
            rect = pygame.Rect(x, y, W, W)
            
            # Priority order for coloring (higher priority first)
            if current and (i, j) == current:
                pygame.draw.rect(SCREEN, Colors.CURRENT, rect)
            elif start and (i, j) == start:
                pygame.draw.rect(SCREEN, Colors.START, rect)
            elif end and (i, j) == end:
                pygame.draw.rect(SCREEN, Colors.END, rect)
            elif solution_path and (i, j) in solution_path:
                pygame.draw.rect(SCREEN, Colors.SOLUTION, rect)
            elif frontier and (i, j) in frontier:
                pygame.draw.rect(SCREEN, Colors.FRONTIER, rect)
            elif visited and (i, j) in visited:
                pygame.draw.rect(SCREEN, Colors.VISITED, rect)
            elif array[i][j] == 1:
                # Wall - draw green square
                pygame.draw.rect(SCREEN, Colors.WALL, rect)
            else:
                # Path - draw black square
                pygame.draw.rect(SCREEN, Colors.PATH, rect)
    
    if SHOW:
        pygame.display.update()

def load_maze(maze_file):
    """Load a new maze file and update display"""
    global array, ROWS, COLS, WIDTH, HEIGHT, W
    
    try:
        array = np.loadtxt(maze_file, dtype=int)
        ROWS, COLS = array.shape
        
        # Recalculate cell size for new maze dimensions
        max_dimension = max(ROWS, COLS)
        W = min(MAX_WINDOW_SIZE // max_dimension, 20)
        W = max(W, 3)
        
        WIDTH, HEIGHT = COLS * W, ROWS * W
        
        if SHOW:
            global SCREEN
            SCREEN = pygame.display.set_mode((WIDTH, HEIGHT))
            pygame.display.set_caption(f'Maze Viewer - {os.path.basename(maze_file)} ({ROWS}x{COLS})')
        
        return True
    except Exception as e:
        print(f"Error loading maze file {maze_file}: {e}")
        return False

def get_maze_files():
    """Get list of all maze files in the folder"""
    try:
        files = [f for f in os.listdir(MAZE_FOLDER) if f.endswith('.txt')]
        files.sort()  # Sort by filename
        return [os.path.join(MAZE_FOLDER, f) for f in files]
    except:
        return [MAZE_FILE]  # Fallback to default file



def main():
    maze_files = get_maze_files()
    current_maze_idx = 0
    
    # Algorithm state
    solution_path = None
    visited = set()
    frontier = set()
    start_pos = None
    end_pos = None
    algorithm_running = False
    
    # Find current maze in the list
    for i, maze_file in enumerate(maze_files):
        if maze_file == MAZE_FILE:
            current_maze_idx = i
            break
    
    # Initialize start and end positions
    start_pos, end_pos = find_start_end(array)
    
    draw_maze(start=start_pos, end=end_pos)
    
    running = True
    clock = pygame.time.Clock()
    
    print(f"Loaded maze: {MAZE_FILE}")
    print(f"Dimensions: {ROWS} x {COLS}")
    print(f"Cell size: {W} pixels")
    print(f"Available mazes: {len(maze_files)}")
    print("\nColor Scheme:")
    print("  Green: Walls")
    print("  Black: Empty paths")
    print("  White: Start point")
    print("  Yellow: End point")
    print("  Red: Visited cells")
    print("  Orange: Frontier cells")
    print("  Magenta: Current cell")
    print("  Blue: Solution path")
    print("\nAlgorithm Controls:")
    print("  1: BFS (Breadth-First Search)")
    print("  2: DFS (Depth-First Search)")
    print("  3: Dijkstra's Algorithm")
    print("  4: A* Search")
    print("  5: Compare All Algorithms")
    print("  C: Clear visualization")
    print("\nGeneral Controls:")
    print("  ESC or Q: Quit")
    print("  SPACE: Refresh display")
    print("  LEFT/RIGHT arrows: Switch between mazes")
    print("  R: Load random maze")
    
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if algorithm_running:
                    continue  # Ignore input during algorithm execution
                    
                if event.key == pygame.K_ESCAPE or event.key == pygame.K_q:
                    running = False
                elif event.key == pygame.K_SPACE:
                    draw_maze(solution_path=solution_path, visited=visited, frontier=frontier,
                             start=start_pos, end=end_pos)
                elif event.key == pygame.K_c:
                    # Clear visualization
                    solution_path = None
                    visited = set()
                    frontier = set()
                    draw_maze(start=start_pos, end=end_pos)
                    print("Visualization cleared")
                elif event.key == pygame.K_1:
                    # BFS Algorithm
                    print("Running BFS...")
                    algorithm_running = True
                    start_time = time.time()
                    solution_path, visited, frontier = bfs_solve(
                        array, start_pos, end_pos, visualize=True, delay=0.0001, draw_callback=draw_maze)
                    end_time = time.time()
                    algorithm_running = False
                    if solution_path:
                        draw_maze(solution_path=solution_path, visited=visited, start=start_pos, end=end_pos)
                        print(f"BFS found path of length {len(solution_path)} in {end_time - start_time:.2f}s")
                        print(f"Visited {len(visited)} cells")
                    else:
                        print("BFS: No path found")
                elif event.key == pygame.K_2:
                    # DFS Algorithm
                    print("Running DFS...")
                    algorithm_running = True
                    start_time = time.time()
                    solution_path, visited, frontier = dfs_solve(
                        array, start_pos, end_pos, visualize=True, delay=0.0001, draw_callback=draw_maze)
                    end_time = time.time()
                    algorithm_running = False
                    if solution_path:
                        draw_maze(solution_path=solution_path, visited=visited, start=start_pos, end=end_pos)
                        print(f"DFS found path of length {len(solution_path)} in {end_time - start_time:.2f}s")
                        print(f"Visited {len(visited)} cells")
                    else:
                        print("DFS: No path found")
                elif event.key == pygame.K_3:
                    # Dijkstra Algorithm
                    print("Running Dijkstra...")
                    algorithm_running = True
                    start_time = time.time()
                    solution_path, visited, frontier = dijkstra_solve(
                        array, start_pos, end_pos, visualize=True, delay=0.0001, draw_callback=draw_maze)
                    end_time = time.time()
                    algorithm_running = False
                    if solution_path:
                        draw_maze(solution_path=solution_path, visited=visited, start=start_pos, end=end_pos)
                        print(f"Dijkstra found path of length {len(solution_path)} in {end_time - start_time:.2f}s")
                        print(f"Visited {len(visited)} cells")
                    else:
                        print("Dijkstra: No path found")
                elif event.key == pygame.K_4:
                    # A* Algorithm
                    print("Running A*...")
                    algorithm_running = True
                    start_time = time.time()
                    solution_path, visited, frontier = astar_solve(
                        array, start_pos, end_pos, visualize=True, delay=0.0001, draw_callback=draw_maze)
                    end_time = time.time()
                    algorithm_running = False
                    if solution_path:
                        draw_maze(solution_path=solution_path, visited=visited, start=start_pos, end=end_pos)
                        print(f"A* found path of length {len(solution_path)} in {end_time - start_time:.2f}s")
                        print(f"Visited {len(visited)} cells")
                    else:
                        print("A*: No path found")
                elif event.key == pygame.K_5:
                    # Compare all algorithms (no visualization)
                    print("\n" + "="*50)
                    print("ALGORITHM COMPARISON")
                    print("="*50)
                    
                    results = compare_algorithms(array, start_pos, end_pos)
                    
                    print("\n" + "-"*70)
                    print(f"{'Algorithm':<12} {'Found':<7} {'Path Length':<12} {'Visited':<10} {'Time (s)':<10}")
                    print("-"*70)
                    
                    for result in results:
                        status = "Yes" if result['found'] else "No"
                        print(f"{result['name']:<12} {status:<7} {result['path_length']:<12} {result['visited_count']:<10} {result['time']:<10.3f}")
                    
                    # Show the best A* result
                    astar_result = results[-1]  # A* is last in the list
                    if astar_result['found']:
                        solution_path = astar_result['path']
                        visited = astar_result['visited']
                        draw_maze(solution_path=solution_path, visited=visited, start=start_pos, end=end_pos)
                        print("\nShowing A* solution (typically most efficient)")
                    print("-"*70)
                elif event.key == pygame.K_LEFT:
                    # Previous maze
                    current_maze_idx = (current_maze_idx - 1) % len(maze_files)
                    if load_maze(maze_files[current_maze_idx]):
                        solution_path = None
                        visited = set()
                        frontier = set()
                        start_pos, end_pos = find_start_end(array)
                        draw_maze(start=start_pos, end=end_pos)
                        print(f"Loaded: {os.path.basename(maze_files[current_maze_idx])} ({ROWS}x{COLS})")
                elif event.key == pygame.K_RIGHT:
                    # Next maze
                    current_maze_idx = (current_maze_idx + 1) % len(maze_files)
                    if load_maze(maze_files[current_maze_idx]):
                        solution_path = None
                        visited = set()
                        frontier = set()
                        start_pos, end_pos = find_start_end(array)
                        draw_maze(start=start_pos, end=end_pos)
                        print(f"Loaded: {os.path.basename(maze_files[current_maze_idx])} ({ROWS}x{COLS})")
                elif event.key == pygame.K_r:
                    # Random maze
                    import random
                    current_maze_idx = random.randint(0, len(maze_files) - 1)
                    if load_maze(maze_files[current_maze_idx]):
                        solution_path = None
                        visited = set()
                        frontier = set()
                        start_pos, end_pos = find_start_end(array)
                        draw_maze(start=start_pos, end=end_pos)
                        print(f"Random maze: {os.path.basename(maze_files[current_maze_idx])} ({ROWS}x{COLS})")
        
        clock.tick(60)  # Limit to 60 FPS

    pygame.quit()

if __name__ == "__main__":
    main()
