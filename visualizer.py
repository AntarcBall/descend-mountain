import matplotlib.pyplot as plt
import numpy as np


def plot_terrain_and_path(Z: np.ndarray, path: list, start_point: tuple, contour_info: dict = None):
    """
    Visualize the terrain as a contour map and overlay the steepest descent path.
    
    Args:
        Z (np.ndarray): A 2D array representing the terrain height map.
        path (list): A list of (row, col) tuples representing the path coordinates.
        start_point (tuple): The (row, col) starting point for the descent.
        contour_info (dict): Optional dictionary with contour information.
    """
    # Create coordinate arrays for plotting
    rows, cols = np.mgrid[0:Z.shape[0], 0:Z.shape[1]]
    
    # Create the figure and axis
    plt.figure(figsize=(12, 10))
    
    # Determine contour levels
    if contour_info and 'contour_levels' in contour_info:
        levels = contour_info['contour_levels']
    else:
        levels = 20  # Default number of levels
    
    # Plot the contour map of the terrain
    contour = plt.contour(cols, rows, Z, levels=levels, colors='gray', alpha=0.6, linewidths=0.8)
    plt.clabel(contour, inline=True, fontsize=8, fmt='%.2f')
    
    # Extract path coordinates
    if len(path) > 0:
        path_rows, path_cols = zip(*path)
        
        # Convert to integer indices if they're floats (from path finding)
        path_rows = [int(r) if isinstance(r, float) else r for r in path_rows]
        path_cols = [int(c) if isinstance(c, float) else c for c in path_cols]
        
        # Plot the descent path
        plt.plot(path_cols, path_rows, 'r-', linewidth=2.5, label='Steepest Descent Path', zorder=5)
        plt.scatter([path_cols[0]], [path_rows[0]], color='red', s=100, zorder=6, label='Path Start')  # Start point
        if len(path_cols) > 1:
            plt.scatter([path_cols[-1]], [path_rows[-1]], color='blue', s=100, zorder=6, label='Path End')  # End point
    
    # Mark the starting point specifically
    plt.scatter(start_point[1], start_point[0], color='green', s=150, marker='o', 
                edgecolors='black', linewidth=2, label='Initial Start Point', zorder=7)
    
    # Set labels and title
    plt.xlabel('Column Index')
    plt.ylabel('Row Index')
    plt.title('Virtual Mountain Contour Map with Steepest Descent Path')
    plt.legend()
    plt.grid(True, alpha=0.3)
    
    # Show the plot
    plt.show()