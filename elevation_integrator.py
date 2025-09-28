"""
Real Elevation Data Integration Module
This module extends the terrain functionality to work with real elevation data
"""
import numpy as np
import math
import json
import requests
import matplotlib.pyplot as plt
from terrain_generator import calculate_gradient
from openlocationcode import openlocationcode as olc


def bbox_from_center(lat, lon, half_size_km=5.0):
    """Calculate 10km × 10km boundary (5km from center)"""
    # Simple spherical approximation (1 degree latitude ≈ 111320 m)
    meters_per_deg_lat = 111320.0
    meters_per_deg_lon = 111320.0 * math.cos(math.radians(lat))
    dlat = (half_size_km * 1000.0) / meters_per_deg_lat
    dlon = (half_size_km * 1000.0) / meters_per_deg_lon
    return (lat - dlat, lon - dlon, lat + dlat, lon + dlon)


def make_grid(min_lat, min_lon, max_lat, max_lon, nx=121, ny=121):
    """Generate grid points for the area"""
    lats = np.linspace(min_lat, max_lat, ny)
    lons = np.linspace(min_lon, max_lon, nx)
    LON, LAT = np.meshgrid(lons, lats)
    return LAT, LON


def fetch_elevations(latlon_points, api_key, batch=256, timeout=30):
    """Fetch elevation data from Google Elevation API"""
    elevations = []
    for i in range(0, len(latlon_points), batch):
        chunk = latlon_points[i:i+batch]
        locations = "|".join(f"{lat:.7f},{lon:.7f}" for lat, lon in chunk)
        url = f"https://maps.googleapis.com/maps/api/elevation/json?locations={locations}&key={api_key}"
        r = requests.get(url, timeout=timeout)
        r.raise_for_status()
        data = r.json()
        if data.get("status") != "OK":
            raise RuntimeError(f"Elevation API error: {data}")
        for res in data["results"]:
            elevations.append(res["elevation"])
    return elevations


def get_real_elevation_data_around_coords(lat, lon, api_key, size=100):
    """
    Fetch real elevation data for the coordinates from Google Elevation API
    
    Args:
        lat (float): Latitude of the center point
        lon (float): Longitude of the center point  
        api_key (str): Google Elevation API key
        size (int): Size of the square terrain (size x size)
    
    Returns:
        np.ndarray: A 2D array representing the terrain height map
    """
    if not api_key or api_key in ["YOUR_API_KEY", "YOUR_API_KEY_HERE", ""]:
        # Return synthetic data if no valid API key
        print("No valid API key provided, using synthetic terrain...")
        return generate_realistic_terrain(size, min_elevation=0.0, max_elevation=1000.0)
    
    try:
        # Calculate bounding box around the center point
        min_lat, min_lon, max_lat, max_lon = bbox_from_center(lat, lon, half_size_km=3.0)  # 6km x 6km area
        
        # Generate grid
        LAT, LON = make_grid(min_lat, min_lon, max_lat, max_lon, nx=size, ny=size)
        ny, nx = LAT.shape
        
        # Get elevation points
        points = [(float(LAT.ravel()[i]), float(LON.ravel()[i])) for i in range(LAT.size)]
        Z_list = fetch_elevations(points, api_key, batch=256)
        Z = np.array(Z_list, dtype=float).reshape((ny, nx))
        
        print(f"Fetched real elevation data for area around {lat}, {lon}")
        print(f"Elevation range: {np.nanmin(Z):.2f}m to {np.nanmax(Z):.2f}m")
        
        return Z
        
    except Exception as e:
        print(f"Error fetching real elevation data: {e}")
        print("Falling back to synthetic terrain...")
        return generate_realistic_terrain(size, min_elevation=0.0, max_elevation=1000.0)


def generate_realistic_terrain(size: int, min_elevation: float = 0.0, max_elevation: float = 1000.0) -> np.ndarray:
    """
    Generate a more realistic terrain using a combination of different noise functions
    to simulate real-world topography instead of just a Gaussian mountain.
    
    Args:
        size (int): The size of the square terrain (size x size).
        min_elevation (float): Minimum elevation value.
        max_elevation (float): Maximum elevation value.
    
    Returns:
        np.ndarray: A 2D array representing the terrain height map.
    """
    x = np.linspace(0, 4*np.pi, size)
    y = np.linspace(0, 4*np.pi, size)
    X, Y = np.meshgrid(x, y)
    
    # Create a more complex terrain using multiple noise functions
    Z = np.zeros((size, size))
    
    # Base terrain with multiple frequency components
    for i in range(1, 5):
        Z += np.sin(X * i / 2) * np.cos(Y * i / 2) / i
    
    # Add some mountain peaks
    for cx, cy in [(size//3, size//3), (2*size//3, 2*size//3), (size//2, size//4)]:
        peak = np.exp(-((X - cx/size*4*np.pi)**2 + (Y - cy/size*4*np.pi)**2) / 2)
        Z += peak * 0.8
    
    # Normalize to the desired elevation range
    Z = (Z - np.min(Z)) / (np.max(Z) - np.min(Z))  # Normalize to [0, 1]
    Z = Z * (max_elevation - min_elevation) + min_elevation  # Scale to desired range
    
    return Z


def integrate_contour_data(terrain: np.ndarray, contour_levels: list = None) -> dict:
    """
    Integrate contour data with the terrain for visualization and pathfinding.
    
    Args:
        terrain (np.ndarray): The terrain height map.
        contour_levels (list): Optional list of elevation levels for contours.
    
    Returns:
        dict: A dictionary containing terrain data and contour information.
    """
    if contour_levels is None:
        # Create contour levels from the terrain data
        min_elev = float(np.nanmin(terrain))
        max_elev = float(np.nanmax(terrain))
        # Create levels every 20m (or 10% of elevation range if smaller)
        elev_range = max_elev - min_elev
        step = max(10.0, elev_range / 20.0)  # At most 20 contour lines
        contour_levels = np.arange(
            np.floor(min_elev / step) * step,
            np.ceil(max_elev / step) * step + step / 2.0,
            step
        )
    
    return {
        'terrain': terrain,
        'contour_levels': contour_levels,
        'min_elevation': float(np.nanmin(terrain)),
        'max_elevation': float(np.nanmax(terrain))
    }