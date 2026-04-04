# Rawr Maze Solver

A Python project for solving and visualizing 2D mazes using classic pathfinding algorithms.

![Maze Solver Demo](maze.gif)

## Overview

This repository provides:

- Multiple maze-solving algorithms in one place
- Real-time algorithm visualization with Pygame
- Console-based maze rendering
- Batch performance analysis across maze datasets

## Algorithms Included

- Breadth-First Search (BFS)
- Depth-First Search (DFS)
- Dijkstra's Algorithm
- A* Search

## Requirements

- Python 3.9+
- `numpy`
- `pygame`

Install dependencies:

```bash
pip install numpy pygame
```

## Quick Start

Run the GUI visualizer:

```bash
python print_gui.py
```

Run console rendering:

```bash
python print_console.py
```

Run algorithm analysis (CSV output):

```bash
python analysis.py
```

## GUI Controls

- `1` -> BFS
- `2` -> DFS
- `3` -> Dijkstra
- `4` -> A*
- `5` -> Compare all algorithms
- `C` -> Clear visualization
- `Left/Right` -> Switch maze file
- `R` -> Load random maze
- `Q` or `Esc` -> Quit

## Notes

- Maze files use integer grids (`1` = wall, `0` = open path).
- Start and end points are detected by solver utilities.
- You can change the default maze in `print_gui.py` by editing `MAZE_FILE`.

## License

This project is for educational and experimental use.