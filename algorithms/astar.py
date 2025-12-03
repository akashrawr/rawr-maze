"""
A* (A-Star) Algorithm for Maze Solving

A* is an informed search algorithm that uses a heuristic to guide its search
toward the goal. It combines the benefits of Dijkstra's algorithm with 
a heuristic function to find optimal paths more efficiently.
"""

import pygame
import heapq
from .utils import get_neighbors, reconstruct_path, heuristic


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