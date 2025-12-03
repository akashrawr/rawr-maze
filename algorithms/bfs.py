"""
Breadth-First Search (BFS) Algorithm for Maze Solving

BFS explores all nodes at the current depth before moving to nodes 
at the next depth level. It guarantees the shortest path in unweighted graphs.
"""

import pygame
from collections import deque
from .utils import get_neighbors, reconstruct_path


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