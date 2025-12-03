"""
Utility functions shared across maze solving algorithms
"""

def get_neighbors(pos, maze_array):
    """Get valid neighboring cells (4-directional)"""
    row, col = pos
    rows, cols = maze_array.shape
    neighbors = []
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]  # up, down, left, right
    
    for dr, dc in directions:
        new_row, new_col = row + dr, col + dc
        if (0 <= new_row < rows and 0 <= new_col < cols and 
            maze_array[new_row][new_col] == 0):  # Valid path cell
            neighbors.append((new_row, new_col))
    
    return neighbors


def reconstruct_path(came_from, start, end):
    """Reconstruct path from came_from dictionary"""
    path = []
    current = end
    while current != start:
        path.append(current)
        current = came_from.get(current)
        if current is None:  # No path found
            return []
    path.append(start)
    return path[::-1]  # Reverse to get start-to-end path


def find_start_end(maze_array):
    """Find suitable start and end points in the maze"""
    rows, cols = maze_array.shape
    
    # Always start from row 2, column 1 if it's a valid path
    start = (2, 1) if rows > 2 and cols > 1 and maze_array[2][1] == 0 else None
    
    # Find all path cells for end point selection
    path_cells = []
    for i in range(rows):
        for j in range(cols):
            if maze_array[i][j] == 0:  # Path cell
                path_cells.append((i, j))
    
    if len(path_cells) < 1:
        return None, None
    
    # If fixed start point is not valid, fall back to first path cell
    if start is None:
        start = path_cells[0]
    
    # Default end point
    end = path_cells[-1]   # Default to last path cell
    
    # Try to find better end point in bottom-right area
    for i, j in path_cells:
        # Prefer bottom-right corner area for end
        if i > 3 * rows // 4 and j > 3 * cols // 4:
            end = (i, j)
    
    return start, end


def heuristic(a, b):
    """Manhattan distance heuristic for A*"""
    return abs(a[0] - b[0]) + abs(a[1] - b[1])