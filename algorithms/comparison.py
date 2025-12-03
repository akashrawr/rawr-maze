"""
Algorithm Comparison and Benchmarking Utilities

This module provides functions to compare the performance of different
maze solving algorithms and generate comprehensive reports.
"""

import time
from .bfs import bfs_solve
from .dfs import dfs_solve
from .dijkstra import dijkstra_solve
from .astar import astar_solve


def compare_algorithms(maze_array, start, end):
    """Compare all algorithms and return performance metrics
    
    Args:
        maze_array: 2D numpy array representing the maze
        start: (row, col) tuple for start position
        end: (row, col) tuple for end position
        
    Returns:
        list: List of dictionaries containing algorithm performance data
    """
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


def benchmark_algorithm(algorithm_func, maze_array, start, end, iterations=10):
    """Benchmark a single algorithm over multiple iterations
    
    Args:
        algorithm_func: Algorithm function to benchmark
        maze_array: 2D numpy array representing the maze
        start: (row, col) tuple for start position
        end: (row, col) tuple for end position
        iterations: Number of iterations to run
        
    Returns:
        dict: Benchmark results including average time, min/max times, etc.
    """
    times = []
    paths = []
    visited_counts = []
    
    for _ in range(iterations):
        start_time = time.time()
        path, visited_cells, _ = algorithm_func(maze_array, start, end, visualize=False)
        end_time = time.time()
        
        times.append(end_time - start_time)
        paths.append(len(path) if path else 0)
        visited_counts.append(len(visited_cells))
    
    return {
        'avg_time': sum(times) / len(times),
        'min_time': min(times),
        'max_time': max(times),
        'avg_path_length': sum(paths) / len(paths) if paths else 0,
        'avg_visited_count': sum(visited_counts) / len(visited_counts),
        'iterations': iterations,
        'success_rate': sum(1 for p in paths if p > 0) / len(paths)
    }