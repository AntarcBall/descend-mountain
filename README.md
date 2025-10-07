# Virtual Mountain Steepest Descent Path Visualization

This project generates a virtual 3D terrain (mountain) and calculates the steepest descent path from a given starting point using gradient descent principles. The terrain and path are visualized using matplotlib.

## Components

The project is divided into four modular components:

### 1. terrain_generator.py
- Generates virtual terrain using a 2D Gaussian function to simulate a mountain shape
- Calculates the numerical gradient of the terrain using NumPy

### 2. path_finder.py
- Calculates the steepest descent path using gradient descent from a starting point
- Uses the gradient information to determine the direction of steepest descent at each step

### 3. visualizer.py
- Creates a contour plot of the terrain
- Overlays the calculated descent path on the contour map
- Marks the starting point and end point of the path

### 4. main.py
- Integrates all modules to execute the complete workflow
- Generates terrain, calculates path, and visualizes the results

## Usage

To run the project:

1. Ensure you have the required dependencies installed:
   ```bash
   pip install -r requirements.txt
   ```

2. Run the main script:
   ```bash
   python main.py
   ```

## Satellite Imagery Feature

The project now supports satellite imagery backgrounds! When properly configured with a Google Maps API key:

- **Automatic Caching**: Satellite images are automatically cached locally to avoid redundant API calls
- **Cache Management**: Use the included cache manager to view or clear cached images
- **Fallback Mode**: If no API key is available, the program works with terrain-only visualization

### Setting up Satellite Imagery

1. Get a Google Maps API key with Static Maps API enabled
2. Add it to your `.env` file:
   ```
   GOOGLE_MAPS_API_KEY=your_actual_api_key_here
   ```
3. Run the program - satellite images will be automatically downloaded and cached

### Cache Management

```bash
# List all cached satellite images
python cache_manager.py list

# Clear all cached images  
python cache_manager.py clear

# Show cache information
python cache_manager.py info
```

## Configuration

You can modify the following parameters in main.py:
- `size`: The size of the terrain grid
- `scale`: Affects the spread of the generated mountain
- `start_point`: Initial position for the descent path (row, col)
- `step_size`: The magnitude of each step in the descent
- `max_iterations`: Maximum number of steps to calculate
- `show_satellite`: Enable/disable satellite imagery background (in visualizer call)