"""
Elevation Data Persistence Module
This module handles saving and loading real elevation data to avoid repeated API calls
"""
import numpy as np
import pickle
import os
from typing import Tuple, Optional


def save_elevation_data(terrain: np.ndarray, location: Tuple[float, float], filename: str = None) -> str:
    """
    Save elevation data to a file for persistent storage
    
    Args:
        terrain (np.ndarray): The terrain height map
        location (Tuple[float, float]): The (latitude, longitude) of the location
        filename (str): Optional filename to use. If not provided, generates from location
    
    Returns:
        str: The filename where data was saved
    """
    if filename is None:
        lat, lon = location
        filename = f"elevation_data_{lat:.6f}_{lon:.6f}.pkl"
    
    data = {
        'terrain': terrain,
        'location': location,
        'shape': terrain.shape,
        'elevation_range': (float(np.nanmin(terrain)), float(np.nanmax(terrain))),
        'timestamp': np.datetime64('now')
    }
    
    with open(filename, 'wb') as f:
        pickle.dump(data, f)
    
    print(f"Elevation data saved to {filename}")
    return filename


def load_elevation_data(location: Tuple[float, float], filename: str = None) -> Optional[np.ndarray]:
    """
    Load elevation data from persistent storage
    
    Args:
        location (Tuple[float, float]): The (latitude, longitude) of the location
        filename (str): Optional filename to load from. If not provided, generates from location
    
    Returns:
        np.ndarray: The terrain height map if found, None otherwise
    """
    if filename is None:
        lat, lon = location
        filename = f"elevation_data_{lat:.6f}_{lon:.6f}.pkl"
    
    if os.path.exists(filename):
        with open(filename, 'rb') as f:
            data = pickle.load(f)
            print(f"Loaded elevation data from {filename}")
            print(f"Elevation range: {data['elevation_range'][0]:.2f}m to {data['elevation_range'][1]:.2f}m")
            return data['terrain']
    else:
        print(f"No saved elevation data found for {filename}")
        return None


def get_cached_elevation_data(lat: float, lon: float, api_key: str = None, size: int = 100):
    """
    Get elevation data, either from cache or fetch from API and cache it
    
    Args:
        lat (float): Latitude of the center point
        lon (float): Longitude of the center point
        api_key (str): Google Elevation API key (if needed to fetch new data)
        size (int): Size of the square terrain (size x size)
    
    Returns:
        np.ndarray: The terrain height map
    """
    from elevation_integrator import get_real_elevation_data_around_coords
    
    location = (lat, lon)
    
    # Try to load from cache first
    cached_data = load_elevation_data(location)
    
    if cached_data is not None:
        print(f"Using cached elevation data for coordinates {lat}, {lon}")
        return cached_data
    else:
        print(f"Fetching new elevation data for coordinates {lat}, {lon}")
        
        if api_key and api_key != "YOUR_API_KEY":
            # Fetch real data and save to cache
            terrain = get_real_elevation_data_around_coords(lat, lon, api_key, size)
            save_elevation_data(terrain, location)
            return terrain
        else:
            # Generate synthetic data as fallback
            from elevation_integrator import generate_realistic_terrain
            print("No valid API key provided, generating synthetic terrain...")
            terrain = generate_realistic_terrain(size, min_elevation=0.0, max_elevation=1000.0)
            save_elevation_data(terrain, location)
            return terrain