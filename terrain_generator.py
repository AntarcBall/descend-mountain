import numpy as np


def generate_terrain(size: int, scale: float, peak_location: tuple = None) -> np.ndarray:
    """
    Generate a virtual terrain (mountain) using a 2D Gaussian function.
    
    Args:
        size (int): The size of the square terrain (size x size).
        scale (float): The scale factor that affects the spread of the mountain.
        peak_location (tuple): The (row, col) location of the mountain peak. 
                              If None, the peak is placed at the center.
    
    Returns:
        np.ndarray: A 2D array representing the terrain height map.
    """
    if peak_location is None:
        peak_row, peak_col = size // 2, size // 2
    else:
        peak_row, peak_col = peak_location

    # Create coordinate arrays
    rows, cols = np.ogrid[:size, :size]
    
    # Calculate distances from peak location
    # Using Gaussian function to simulate a mountain shape
    # This creates a peak at the specified location
    terrain = np.exp(-((rows - peak_row)**2 + (cols - peak_col)**2) / (2 * scale**2))
    
    return terrain


def calculate_gradient(Z: np.ndarray) -> tuple:
    """
    Calculate the numerical gradient of the terrain.
    
    Args:
        Z (np.ndarray): A 2D array representing the terrain height map.
        
    Returns:
        tuple: A tuple containing (Gx, Gy) where Gx is the gradient in x-direction 
               (column-wise) and Gy is the gradient in y-direction (row-wise).
    """
    # Calculate the gradient using NumPy's gradient function
    # The function returns gradients along each axis
    Gy, Gx = np.gradient(Z)
    
    return Gx, Gy