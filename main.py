from terrain_generator import calculate_gradient
from path_finder import find_steepest_descent_path
from visualizer import plot_terrain_and_path
from elevation_persistence import get_cached_elevation_data, load_elevation_data
from elevation_integrator import integrate_contour_data
import numpy as np
from dotenv import load_dotenv
import os


def main():
    # Load environment variables from .env file
    load_dotenv()
    
    # Coordinates to use: Daegu, South Korea (35.706667, 128.459361)
    target_lat = 35.706667
    target_lon = 128.459361
    size = 100  # Size of the terrain (100x100)
    
    print(f"Accessing elevation data for coordinates: {target_lat}, {target_lon}")
    
    # Get API key from environment variable
    API_KEY = os.getenv('GOOGLE_ELEVATION_API_KEY', 'YOUR_API_KEY')
    print(f"Using API key from environment: {'Yes' if API_KEY and API_KEY != 'YOUR_API_KEY' else 'No (using default)'}")
    
    # Get elevation data from cache, or fetch and cache if not available
    terrain = get_cached_elevation_data(target_lat, target_lon, API_KEY, size)
    
    # Integrate contour data
    contour_info = integrate_contour_data(terrain)
    
    print(f"Terrain elevation range: {contour_info['min_elevation']:.2f} - {contour_info['max_elevation']:.2f} meters")
    
    print("Setting start point and calculating steepest descent path...")
    start_point = (68, 53)  # Starting point (row, col) - away from the center for more complex path
    step_size = 0.1  # Step size for each iteration (reduced for more stable path)
    max_iterations = 300  # Maximum number of steps in the path
    
    path = find_steepest_descent_path(terrain, start_point, step_size, max_iterations)
    
    print(f"Path calculated with {len(path)} points.")
    
    # Print first few and last few points to verify the path
    if len(path) > 0:
        print(f"Start point: {path[0]}")
        if len(path) > 5:
            print(f"First 5 points: {path[:5]}")
            print(f"Last 5 points: {path[-5:]}")
        else:
            print(f"All points: {path}")
        print(f"End point: {path[-1]}")
    
    print("Visualizing terrain and path...")
    # Pass coordinates to enable satellite background
    coordinates = (target_lat, target_lon)
    plot_terrain_and_path(terrain, path, start_point, contour_info, coordinates=coordinates, show_satellite=True)
    
    print("Visualization complete.")
    
    # Information about data source
    print("Note: The map is based on coordinates 35.706667, 128.459361 (Daegu, South Korea)")
    cached_data = load_elevation_data((target_lat, target_lon))
    if cached_data is not None:
        print("Using locally cached elevation data (no API calls needed).")
        if API_KEY == "YOUR_API_KEY" or not API_KEY or API_KEY == "YOUR_API_KEY_HERE":
            print("No valid API key provided in .env file, using cached synthetic data.")
        else:
            print("Real elevation data from API was cached for future use.")
    else:
        print("No local cache found. Please set your API key in .env file and run once to create cache.")
        print("To set your API key:")
        print("1. Get a Google Elevation API key from: https://console.cloud.google.com/apis/credentials")
        print("2. Edit the .env file and replace 'YOUR_API_KEY_HERE' with your actual API key")
        print("3. Run this script again to fetch and cache the real elevation data")


if __name__ == "__main__":
    main()