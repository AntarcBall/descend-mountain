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

## Configuration

You can modify the following parameters in main.py:
- `size`: The size of the terrain grid
- `scale`: Affects the spread of the generated mountain
- `start_point`: Initial position for the descent path (row, col)
- `step_size`: The magnitude of each step in the descent
- `max_iterations`: Maximum number of steps to calculate