import matplotlib.pyplot as plt
import matplotlib.patheffects
import numpy as np
import requests
from PIL import Image
from io import BytesIO
import os
from dotenv import load_dotenv


def get_satellite_image(lat: float, lon: float, zoom: int = 15, size: str = "640x640", api_key: str = None):
    """
    Fetch satellite image from Google Static Maps API with local caching
    
    Args:
        lat (float): Latitude of the center point
        lon (float): Longitude of the center point
        zoom (int): Zoom level (1-20)
        size (str): Image size in format "widthxheight"
        api_key (str): Google Maps API key
    
    Returns:
        PIL.Image or None: Satellite image or None if failed
    """
    # Generate cache filename based on coordinates, zoom, and size
    cache_filename = f"satellite_cache_{lat:.6f}_{lon:.6f}_z{zoom}_{size}.png"
    
    # Check if cached image exists
    if os.path.exists(cache_filename):
        try:
            cached_image = Image.open(cache_filename)
            print(f"Loaded satellite image from cache: {cache_filename}")
            return cached_image
        except Exception as e:
            print(f"Error loading cached image {cache_filename}: {e}")
            # Continue to fetch new image if cache is corrupted
    
    if not api_key or api_key == "YOUR_API_KEY":
        print("Warning: No valid API key provided for satellite imagery")
        return None
    
    try:
        # Google Static Maps API URL for satellite imagery
        url = f"https://maps.googleapis.com/maps/api/staticmap"
        params = {
            'center': f"{lat},{lon}",
            'zoom': zoom,
            'size': size,
            'maptype': 'satellite',
            'key': api_key
        }
        
        print(f"Fetching satellite image for {lat:.6f}, {lon:.6f} (zoom: {zoom}, size: {size})...")
        response = requests.get(url, params=params, timeout=10)
        if response.status_code == 200:
            image = Image.open(BytesIO(response.content))
            
            # Save to cache
            try:
                image.save(cache_filename, "PNG")
                print(f"Satellite image cached as: {cache_filename}")
            except Exception as e:
                print(f"Warning: Could not cache satellite image: {e}")
            
            return image
        else:
            print(f"Failed to fetch satellite image: HTTP {response.status_code}")
            return None
            
    except Exception as e:
        print(f"Error fetching satellite image: {e}")
        return None


def clear_satellite_cache():
    """
    Clear all cached satellite images
    """
    import glob
    
    cache_files = glob.glob("satellite_cache_*.png")
    if cache_files:
        for cache_file in cache_files:
            try:
                os.remove(cache_file)
                print(f"Deleted cache file: {cache_file}")
            except Exception as e:
                print(f"Error deleting cache file {cache_file}: {e}")
        print(f"Cleared {len(cache_files)} cached satellite images")
    else:
        print("No satellite cache files found")


def list_satellite_cache():
    """
    List all cached satellite images with their file sizes
    """
    import glob
    
    cache_files = glob.glob("satellite_cache_*.png")
    if cache_files:
        total_size = 0
        print("Cached satellite images:")
        for cache_file in cache_files:
            try:
                size = os.path.getsize(cache_file)
                total_size += size
                print(f"  {cache_file}: {size / 1024:.1f} KB")
            except Exception as e:
                print(f"  {cache_file}: Error reading size - {e}")
        print(f"Total cache size: {total_size / 1024:.1f} KB")
    else:
        print("No satellite cache files found")


def calculate_extent_from_coordinates(lat: float, lon: float, terrain_size: int, half_size_km: float = 5.0):
    """
    Calculate the extent (bounds) for the satellite image based on coordinates
    
    Args:
        lat (float): Center latitude
        lon (float): Center longitude  
        terrain_size (int): Size of the terrain grid
        half_size_km (float): Half size of the area in kilometers
    
    Returns:
        tuple: (left, right, bottom, top) extent for matplotlib
    """
    # Simple conversion from km to degrees (approximate)
    meters_per_deg_lat = 111320.0
    meters_per_deg_lon = 111320.0 * np.cos(np.radians(lat))
    
    dlat = (half_size_km * 1000.0) / meters_per_deg_lat
    dlon = (half_size_km * 1000.0) / meters_per_deg_lon
    
    # Return extent in format expected by matplotlib imshow
    # (left, right, bottom, top)
    return (0, terrain_size, 0, terrain_size)


def plot_terrain_and_path(Z: np.ndarray, path: list, start_point: tuple, contour_info: dict = None, 
                          coordinates: tuple = None, show_satellite: bool = True):
    """
    Visualize the terrain as a contour map and overlay the steepest descent path.
    Optionally show satellite imagery as background.
    
    Args:
        Z (np.ndarray): A 2D array representing the terrain height map.
        path (list): A list of (row, col) tuples representing the path coordinates.
        start_point (tuple): The (row, col) starting point for the descent.
        contour_info (dict): Optional dictionary with contour information.
        coordinates (tuple): Optional (lat, lon) tuple for satellite imagery.
        show_satellite (bool): Whether to show satellite imagery background.
    """
    # Load environment variables for API key
    load_dotenv()
    
    # Create coordinate arrays for plotting
    rows, cols = np.mgrid[0:Z.shape[0], 0:Z.shape[1]]
    
    # Create the figure and axis
    fig, ax = plt.subplots(figsize=(12, 10))
    
    # Try to fetch and display satellite image as background
    satellite_img = None
    if show_satellite and coordinates:
        api_key = os.getenv('GOOGLE_MAPS_API_KEY', os.getenv('GOOGLE_ELEVATION_API_KEY', 'YOUR_API_KEY'))
        satellite_img = get_satellite_image(coordinates[0], coordinates[1], zoom=14, api_key=api_key)
        
        if satellite_img:
            # Calculate extent for the satellite image
            extent = calculate_extent_from_coordinates(coordinates[0], coordinates[1], Z.shape[0])
            
            # Display satellite image as background
            ax.imshow(satellite_img, extent=extent, aspect='equal', alpha=0.7, zorder=1)
            print("Satellite imagery loaded successfully")
        else:
            print("Using terrain visualization without satellite background")
    
    # Determine contour levels
    if contour_info and 'contour_levels' in contour_info:
        levels = contour_info['contour_levels']
    else:
        levels = 15  # Reduced for better visibility over satellite image
    
    # Plot the contour map of the terrain
    contour_colors = 'white' if satellite_img else 'gray'
    contour_alpha = 0.8 if satellite_img else 0.6
    contour = ax.contour(cols, rows, Z, levels=levels, colors=contour_colors, 
                        alpha=contour_alpha, linewidths=1.2, zorder=3)
    
    # Add contour labels with background for better visibility on satellite images
    if satellite_img:
        # For satellite background, use white labels with black outline
        labels = ax.clabel(contour, inline=True, fontsize=9, fmt='%.0fm', colors='white')
        for label in labels:
            label.set_path_effects([matplotlib.patheffects.withStroke(linewidth=2, foreground='black')])
    else:
        # For regular background, use simple labels
        ax.clabel(contour, inline=True, fontsize=8, fmt='%.0fm')
    
    # Extract path coordinates
    if len(path) > 0:
        path_rows, path_cols = zip(*path)
        
        # Convert to integer indices if they're floats (from path finding)
        path_rows = [int(r) if isinstance(r, float) else r for r in path_rows]
        path_cols = [int(c) if isinstance(c, float) else c for c in path_cols]
        
        # Plot the descent path with enhanced visibility
        ax.plot(path_cols, path_rows, 'red', linewidth=4, label='Steepest Descent Path', 
               zorder=5, alpha=0.9)
        ax.plot(path_cols, path_rows, 'yellow', linewidth=2, zorder=6, alpha=0.8)
        
        # Mark start and end points with enhanced visibility
        ax.scatter([path_cols[0]], [path_rows[0]], color='lime', s=150, zorder=7, 
                  label='Path Start', edgecolors='black', linewidth=2)
        if len(path_cols) > 1:
            ax.scatter([path_cols[-1]], [path_rows[-1]], color='blue', s=150, zorder=7, 
                      label='Path End', edgecolors='white', linewidth=2)
    
    # Mark the starting point specifically
    ax.scatter(start_point[1], start_point[0], color='red', s=200, marker='*', 
              edgecolors='white', linewidth=3, label='Initial Start Point', zorder=8)
    
    # Set labels and title
    ax.set_xlabel('Column Index (East →)', fontsize=12)
    ax.set_ylabel('Row Index (North ↑)', fontsize=12)
    
    title = 'Terrain Contour Map with Steepest Descent Path'
    if coordinates:
        title += f'\nLocation: {coordinates[0]:.6f}°N, {coordinates[1]:.6f}°E'
    if satellite_img:
        title += ' (Satellite Background)'
    
    ax.set_title(title, fontsize=14, pad=20)
    ax.legend(loc='upper right', framealpha=0.9)
    ax.grid(True, alpha=0.3, zorder=2)
    
    # Set equal aspect ratio for better visualization
    ax.set_aspect('equal')
    
    # Adjust layout and show
    plt.tight_layout()
    plt.show()