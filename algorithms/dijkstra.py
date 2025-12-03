"""
Dijkstra's Algorithm for Maze Solving

Dijkstra's algorithm finds the shortest path in weighted graphs.
In a maze where all edges have weight 1, it behaves similarly to BFS
but demonstrates the priority queue approach used for weighted graphs.
"""

import pygame
import heapq
from .utils import get_neighbors, reconstruct_path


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