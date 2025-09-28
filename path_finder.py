import numpy as np
from terrain_generator import calculate_gradient


def find_steepest_descent_path(Z: np.ndarray, start_point: tuple, step_size: float, max_iterations: int) -> list:
    """
    Find the steepest descent path from a starting point on the terrain.
    
    Args:
        Z (np.ndarray): A 2D array representing the terrain height map.
        start_point (tuple): The (row, col) starting point for the descent.
        step_size (float): The size of each step in the descent.
        max_iterations (int): The maximum number of iterations to perform.
        
    Returns:
        list: A list of (row, col) tuples representing the path coordinates.
    """
    # Calculate gradients once for the entire terrain
    Gx, Gy = calculate_gradient(Z)
    
    path = [start_point]
    current_row, current_col = start_point
    
    for i in range(max_iterations):
        # Ensure we're working with valid indices for array access
        row_idx = max(0, min(int(current_row), Z.shape[0] - 1))
        col_idx = max(0, min(int(current_col), Z.shape[1] - 1))
        
        # Get gradient values at current position
        grad_x = Gx[row_idx, col_idx]
        grad_y = Gy[row_idx, col_idx]
        
        # Calculate the new position by moving in the direction of steepest descent
        # The gradient points in the direction of steepest ascent, so we negate it
        new_row = current_row - step_size * grad_y
        new_col = current_col - step_size * grad_x
        
        # Check if we've reached the edge of the terrain
        if new_row < 0 or new_row >= Z.shape[0] or new_col < 0 or new_col >= Z.shape[1]:
            # Add the last valid position before going out of bounds
            path.append((new_row, new_col))
            break
        
        # Check if the step would result in no significant movement
        if abs(new_row - current_row) < 1e-6 and abs(new_col - current_col) < 1e-6:
            # If there's no movement, we've likely reached a local minimum
            break
        
        # Add the new position to the path
        path.append((new_row, new_col))
        
        # Update current position
        current_row, current_col = new_row, new_col
        
        # Check if the gradient is close to zero (near a local minimum)
        gradient_magnitude = np.sqrt(grad_x**2 + grad_y**2)
        if gradient_magnitude < 1e-6:
            break
    
    return path