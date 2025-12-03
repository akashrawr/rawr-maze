"""
Maze Solving Algorithms Package

This package contains various pathfinding algorithms for solving mazes:
- BFS (Breadth-First Search)
- DFS (Depth-First Search)  
- Dijkstra's Algorithm
- A* (A-Star) Search

Each algorithm is implemented in its own module for better organization
and maintainability.
"""

# Import algorithms from individual modules
from .bfs import bfs_solve
from .dfs import dfs_solve
from .dijkstra import dijkstra_solve
from .astar import astar_solve

# Import utility functions
from .utils import find_start_end, get_neighbors, reconstruct_path, heuristic

# Import comparison functions
from .comparison import compare_algorithms, benchmark_algorithm

# Define what gets imported with "from algorithms import *"
__all__ = [
    'bfs_solve',
    'dfs_solve', 
    'dijkstra_solve',
    'astar_solve',
    'find_start_end',
    'get_neighbors',
    'reconstruct_path',
    'heuristic',
    'compare_algorithms',
    'benchmark_algorithm'
]