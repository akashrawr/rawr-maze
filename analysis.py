"""
Comprehensive Maze Algorithm Analysis

This script runs all pathfinding algorithms (BFS, DFS, Dijkstra, A*) on all maze files
in the dataset and generates a detailed CSV report with timing analysis, winners,
averages, and win statistics.
"""

import os
import csv
import time
import numpy as np
from algorithms import bfs_solve, dfs_solve, dijkstra_solve, astar_solve, find_start_end


def analyze_maze_file(maze_file):
    """
    Analyze a single maze file with all algorithms
    
    Args:
        maze_file: Path to the maze file
        
    Returns:
        dict: Results for all algorithms including timing and success
    """
    try:
        # Load maze
        array = np.loadtxt(maze_file, dtype=int)
        start, end = find_start_end(array)
        
        if start is None or end is None:
            return None
        
        algorithms = {
            'BFS': bfs_solve,
            'DFS': dfs_solve,
            'Dijkstra': dijkstra_solve,
            'A*': astar_solve
        }
        
        results = {
            'maze_file': os.path.basename(maze_file),
            'maze_size': f"{array.shape[0]}x{array.shape[1]}",
            'total_cells': array.shape[0] * array.shape[1]
        }
        
        # Test each algorithm
        for name, algorithm in algorithms.items():
            start_time = time.perf_counter()
            path, visited, _ = algorithm(array, start, end, visualize=False)
            end_time = time.perf_counter()
            
            execution_time = end_time - start_time
            results[f'{name}_time'] = execution_time
            results[f'{name}_path_length'] = len(path) if path else 0
            results[f'{name}_visited_count'] = len(visited)
            results[f'{name}_success'] = len(path) > 0
        
        # Determine winner (fastest successful algorithm)
        successful_times = {}
        for name in algorithms.keys():
            if results[f'{name}_success']:
                successful_times[name] = results[f'{name}_time']
        
        if successful_times:
            winner = min(successful_times.keys(), key=lambda x: successful_times[x])
            results['winner'] = winner
            results['winning_time'] = successful_times[winner]
        else:
            results['winner'] = 'None'
            results['winning_time'] = float('inf')
        
        return results
        
    except Exception as e:
        print(f"Error processing {maze_file}: {str(e)}")
        return None


def run_comprehensive_analysis():
    """
    Run analysis on all maze files and generate comprehensive CSV report
    """
    # Configuration
    maze_folder = 'archive/mazes'
    output_file = 'output/maze_algorithm_analysis.csv'
    
    print("Starting Comprehensive Maze Algorithm Analysis...")
    print(f"Analyzing mazes in: {maze_folder}")
    print(f"Output file: {output_file}")
    print("-" * 60)
    
    # Get all maze files
    try:
        maze_files = [f for f in os.listdir(maze_folder) if f.endswith('.txt')]
        maze_files.sort()  # Sort for consistent ordering
        total_mazes = len(maze_files)
        print(f"Found {total_mazes} maze files to analyze")
    except Exception as e:
        print(f"Error accessing maze folder: {e}")
        return
    
    # Prepare CSV headers
    algorithm_names = ['BFS', 'DFS', 'Dijkstra', 'A*']
    headers = [
        'maze_file', 'maze_size', 'total_cells'
    ]
    
    # Add algorithm-specific columns
    for alg in algorithm_names:
        headers.extend([
            f'{alg}_time',
            f'{alg}_path_length', 
            f'{alg}_visited_count',
            f'{alg}_success'
        ])
    
    headers.extend(['winner', 'winning_time'])
    
    # Initialize tracking variables
    all_results = []
    algorithm_times = {alg: [] for alg in algorithm_names}
    win_counts = {alg: 0 for alg in algorithm_names}
    win_counts['None'] = 0  # For cases where no algorithm succeeds
    
    # Process each maze file
    processed_count = 0
    
    with open(output_file, 'w', newline='', encoding='utf-8') as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=headers)
        writer.writeheader()
        
        for i, maze_file in enumerate(maze_files):
            maze_path = os.path.join(maze_folder, maze_file)
            
            # Progress indicator
            if (i + 1) % 100 == 0 or i == 0:
                print(f"Processing maze {i + 1}/{total_mazes}: {maze_file}")
            
            # Analyze maze
            result = analyze_maze_file(maze_path)
            
            if result is not None:
                # Write result to CSV
                writer.writerow(result)
                all_results.append(result)
                processed_count += 1
                
                # Track algorithm performance
                for alg in algorithm_names:
                    if result[f'{alg}_success']:
                        algorithm_times[alg].append(result[f'{alg}_time'])
                
                # Track wins
                winner = result['winner']
                if winner in win_counts:
                    win_counts[winner] += 1
        
        print(f"\nSuccessfully processed {processed_count}/{total_mazes} mazes")
        
        # Calculate and write average times row
        print("Calculating average performance...")
        avg_row = {'maze_file': '--- AVERAGES ---', 'maze_size': '', 'total_cells': ''}
        
        for alg in algorithm_names:
            if algorithm_times[alg]:
                avg_time = sum(algorithm_times[alg]) / len(algorithm_times[alg])
                avg_row[f'{alg}_time'] = f"{avg_time:.6f}"
                avg_row[f'{alg}_path_length'] = ''
                avg_row[f'{alg}_visited_count'] = ''
                avg_row[f'{alg}_success'] = f"{len(algorithm_times[alg])}/{processed_count}"
            else:
                avg_row[f'{alg}_time'] = 'N/A'
                avg_row[f'{alg}_path_length'] = ''
                avg_row[f'{alg}_visited_count'] = ''
                avg_row[f'{alg}_success'] = '0'
        
        avg_row['winner'] = 'Average Times'
        avg_row['winning_time'] = ''
        writer.writerow(avg_row)
        
        # Calculate and write win counts row
        print("Calculating win statistics...")
        win_row = {'maze_file': '--- WIN COUNTS ---', 'maze_size': '', 'total_cells': ''}
        
        for alg in algorithm_names:
            win_percentage = (win_counts[alg] / processed_count) * 100 if processed_count > 0 else 0
            win_row[f'{alg}_time'] = f"{win_counts[alg]} ({win_percentage:.1f}%)"
            win_row[f'{alg}_path_length'] = ''
            win_row[f'{alg}_visited_count'] = ''
            win_row[f'{alg}_success'] = ''
        
        # Determine overall champion
        if processed_count > 0:
            overall_winner = max(win_counts.keys(), key=lambda x: win_counts[x] if x != 'None' else -1)
            if overall_winner != 'None':
                win_row['winner'] = f"🥇 {overall_winner}"
            else:
                win_row['winner'] = "No Clear Winner"
        else:
            win_row['winner'] = "No Data"
        
        win_row['winning_time'] = f"Total Processed: {processed_count}"
        writer.writerow(win_row)
    
    # Print summary statistics
    print("\n" + "=" * 60)
    print("ANALYSIS COMPLETE - SUMMARY STATISTICS")
    print("=" * 60)
    
    print(f"Total mazes analyzed: {processed_count}")
    print(f"Results saved to: {output_file}")
    
    print("\nWIN STATISTICS:")
    for alg in algorithm_names:
        percentage = (win_counts[alg] / processed_count) * 100 if processed_count > 0 else 0
        print(f"   {alg:<10}: {win_counts[alg]:>4} wins ({percentage:>5.1f}%)")
    
    if win_counts['None'] > 0:
        percentage = (win_counts['None'] / processed_count) * 100
        print(f"   {'No Winner':<10}: {win_counts['None']:>4} cases ({percentage:>5.1f}%)")
    
    print("\n⏱AVERAGE EXECUTION TIMES:")
    for alg in algorithm_names:
        if algorithm_times[alg]:
            avg_time = sum(algorithm_times[alg]) / len(algorithm_times[alg])
            print(f"   {alg:<10}: {avg_time:.6f} seconds")
        else:
            print(f"   {alg:<10}: No successful runs")
    
    # Find overall performance leader
    if any(algorithm_times.values()):
        fastest_alg = min(algorithm_names, 
                         key=lambda x: sum(algorithm_times[x])/len(algorithm_times[x]) 
                         if algorithm_times[x] else float('inf'))
        most_wins_alg = max(algorithm_names, key=lambda x: win_counts[x])
        
        print(f"\nFastest Algorithm (by average time): {fastest_alg}")
        print(f"Most Wins: {most_wins_alg}")
    
    print("\nAnalysis complete! Check the CSV file for detailed results.")
    print("=" * 60)


if __name__ == "__main__":
    run_comprehensive_analysis()
