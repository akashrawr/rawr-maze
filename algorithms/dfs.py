"""
Depth-First Search (DFS) Algorithm for Maze Solving

DFS explores as far as possible along each branch before backtracking.
It may not find the shortest path but uses less memory than BFS.
"""

import pygame
from .utils import get_neighbors, reconstruct_path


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