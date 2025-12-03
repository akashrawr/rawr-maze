import numpy as np

# ANSI escape codes for colors
GREEN = "\033[38;2;0;255;0m"   # RGB green
RESET = "\033[0m"

array = np.loadtxt('archive/imperfect_maze/maze0_dim52.txt', dtype=int)

# Print maze with colors
for row in array:
    line = ""
    for cell in row:
        if cell == 1:
            # Wall → green block
            line += f"{GREEN}█{RESET}"
        else:
            # Path → space
            line += " "
    print(line)
