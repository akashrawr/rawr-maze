"""
Maze Solving Algorithms

This module contains implementations of various pathfinding algorithms
for solving mazes: BFS, DFS, Dijkstra, and A*.
"""

import heapq
from collections import deque
import pygame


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
    
    # Find all path cells
    path_cells = []
    for i in range(rows):
        for j in range(cols):
            if maze_array[i][j] == 0:  # Path cell
                path_cells.append((i, j))
    
    if len(path_cells) < 2:
        return None, None
    
    # Use corners or edges as start/end if possible
    start = path_cells[0]  # Default to first path cell
    end = path_cells[-1]   # Default to last path cell
    
    # Try to find better start/end points
    for i, j in path_cells:
        # Prefer top-left corner area for start
        if i < rows // 4 and j < cols // 4:
            start = (i, j)
        # Prefer bottom-right corner area for end
        if i > 3 * rows // 4 and j > 3 * cols // 4:
            end = (i, j)
    
    return start, end


def bfs_solve(maze_array, start, end, visualize=False, delay=0.01, draw_callback=None):
    """Breadth-First Search algorithm
    
    Args:
        maze_array: 2D numpy array representing the maze
        start: (row, col) tuple for start position
        end: (row, col) tuple for end position
        visualize: Whether to show step-by-step visualization
        delay: Delay between visualization steps in seconds
        draw_callback: Function to call for visualization updates
        
    Returns:
        tuple: (path, visited_set, frontier_set)
    """
    if start is None or end is None:
        return [], set(), set()
    
    queue = deque([start])
    visited = set([start])
    came_from = {start: None}
    frontier = set([start])
    
    while queue:
        if visualize and draw_callback:
            current = queue[0] if queue else None
            draw_callback(visited=visited, frontier=frontier, current=current, start=start, end=end)
            pygame.time.wait(int(delay * 1000))
            
            # Check for quit events during visualization
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    return [], visited, frontier
        
        current = queue.popleft()
        frontier.discard(current)
        
        if current == end:
            path = reconstruct_path(came_from, start, end)
            return path, visited, frontier
        
        for neighbor in get_neighbors(current, maze_array):
            if neighbor not in visited:
                visited.add(neighbor)
                frontier.add(neighbor)
                came_from[neighbor] = current
                queue.append(neighbor)
    
    return [], visited, frontier  # No path found


def dfs_solve(maze_array, start, end, visualize=False, delay=0.01, draw_callback=None):
    """Depth-First Search algorithm
    
    Args:
        maze_array: 2D numpy array representing the maze
        start: (row, col) tuple for start position
        end: (row, col) tuple for end position
        visualize: Whether to show step-by-step visualization
        delay: Delay between visualization steps in seconds
        draw_callback: Function to call for visualization updates
        
    Returns:
        tuple: (path, visited_set, frontier_set)
    """
    if start is None or end is None:
        return [], set(), set()
    
    stack = [start]
    visited = set([start])
    came_from = {start: None}
    frontier = set([start])
    
    while stack:
        if visualize and draw_callback:
            current = stack[-1] if stack else None
            draw_callback(visited=visited, frontier=frontier, current=current, start=start, end=end)
            pygame.time.wait(int(delay * 1000))
            
            # Check for quit events during visualization
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    return [], visited, frontier
        
        current = stack.pop()
        frontier.discard(current)
        
        if current == end:
            path = reconstruct_path(came_from, start, end)
            return path, visited, frontier
        
        for neighbor in get_neighbors(current, maze_array):
            if neighbor not in visited:
                visited.add(neighbor)
                frontier.add(neighbor)
                came_from[neighbor] = current
                stack.append(neighbor)
    
    return [], visited, frontier  # No path found


def dijkstra_solve(maze_array, start, end, visualize=False, delay=0.01, draw_callback=None):
    """Dijkstra's algorithm (all edges have weight 1 in a maze)
    
    Args:
        maze_array: 2D numpy array representing the maze
        start: (row, col) tuple for start position
        end: (row, col) tuple for end position
        visualize: Whether to show step-by-step visualization
        delay: Delay between visualization steps in seconds
        draw_callback: Function to call for visualization updates
        
    Returns:
        tuple: (path, visited_set, frontier_set)
    """
    if start is None or end is None:
        return [], set(), set()
    
    heap = [(0, start)]
    distances = {start: 0}
    visited = set()
    came_from = {start: None}
    frontier = set([start])
    
    while heap:
        if visualize and draw_callback:
            current = heap[0][1] if heap else None
            draw_callback(visited=visited, frontier=frontier, current=current, start=start, end=end)
            pygame.time.wait(int(delay * 1000))
            
            # Check for quit events during visualization
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    return [], visited, frontier
        
        current_dist, current = heapq.heappop(heap)
        frontier.discard(current)
        
        if current in visited:
            continue
            
        visited.add(current)
        
        if current == end:
            path = reconstruct_path(came_from, start, end)
            return path, visited, frontier
        
        for neighbor in get_neighbors(current, maze_array):
            if neighbor not in visited:
                new_dist = current_dist + 1
                if neighbor not in distances or new_dist < distances[neighbor]:
                    distances[neighbor] = new_dist
                    came_from[neighbor] = current
                    heapq.heappush(heap, (new_dist, neighbor))
                    frontier.add(neighbor)
    
    return [], visited, frontier  # No path found


def heuristic(a, b):
    """Manhattan distance heuristic for A*"""
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def astar_solve(maze_array, start, end, visualize=False, delay=0.01, draw_callback=None):
    """A* search algorithm
    
    Args:
        maze_array: 2D numpy array representing the maze
        start: (row, col) tuple for start position
        end: (row, col) tuple for end position
        visualize: Whether to show step-by-step visualization
        delay: Delay between visualization steps in seconds
        draw_callback: Function to call for visualization updates
        
    Returns:
        tuple: (path, visited_set, frontier_set)
    """
    if start is None or end is None:
        return [], set(), set()
    
    heap = [(0, start)]
    g_scores = {start: 0}
    f_scores = {start: heuristic(start, end)}
    visited = set()
    came_from = {start: None}
    frontier = set([start])
    
    while heap:
        if visualize and draw_callback:
            current = heap[0][1] if heap else None
            draw_callback(visited=visited, frontier=frontier, current=current, start=start, end=end)
            pygame.time.wait(int(delay * 1000))
            
            # Check for quit events during visualization
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    return [], visited, frontier
        
        current_f, current = heapq.heappop(heap)
        frontier.discard(current)
        
        if current in visited:
            continue
            
        visited.add(current)
        
        if current == end:
            path = reconstruct_path(came_from, start, end)
            return path, visited, frontier
        
        for neighbor in get_neighbors(current, maze_array):
            if neighbor not in visited:
                tentative_g = g_scores[current] + 1
                
                if neighbor not in g_scores or tentative_g < g_scores[neighbor]:
                    came_from[neighbor] = current
                    g_scores[neighbor] = tentative_g
                    f_scores[neighbor] = tentative_g + heuristic(neighbor, end)
                    heapq.heappush(heap, (f_scores[neighbor], neighbor))
                    frontier.add(neighbor)
    
    return [], visited, frontier  # No path found


def compare_algorithms(maze_array, start, end):
    """Compare all algorithms and return performance metrics
    
    Args:
        maze_array: 2D numpy array representing the maze
        start: (row, col) tuple for start position
        end: (row, col) tuple for end position
        
    Returns:
        list: List of dictionaries containing algorithm performance data
    """
    import time
    
    algorithms = [
        ("BFS", bfs_solve),
        ("DFS", dfs_solve),
        ("Dijkstra", dijkstra_solve),
        ("A*", astar_solve)
    ]
    
    results = []
    for name, algorithm in algorithms:
        start_time = time.time()
        path, visited_cells, _ = algorithm(maze_array, start, end, visualize=False)
        end_time = time.time()
        
        results.append({
            'name': name,
            'path_length': len(path) if path else 0,
            'visited_count': len(visited_cells),
            'time': end_time - start_time,
            'found': len(path) > 0,
            'path': path,
            'visited': visited_cells
        })
    
    return results