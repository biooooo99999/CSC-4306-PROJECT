# DesignAlgorithm Project

A collection of interactive graph algorithm visualizers built with Python (Flask) and JavaScript (SVG).

## Projects Included

### 1. Kruskal's MST Visualizer
- **Location:** `/Kruskal_Project`
- **Description:** Visualizes Kruskal's algorithm for finding the Minimum Spanning Tree.
- **Features:** Step-by-step execution, cycle detection visualization, and custom graph input.

### 2. Prim's vs Dijkstra Comparator
- **Location:** `/Prim's vs Dijkstra`
- **Description:** A side-by-side comparison of Prim's Algorithm (MST) and Dijkstra's Algorithm (Shortest Path).
- **Features:** Visualizes the difference between how both greedy algorithms pick edges, edge overlap analysis, and runtime comparison.

## How to Run

1. **Install Dependencies:**
   ```bash
   pip install flask flask-cors
   ```

2. **Run a Project:**
   Navigate to the project directory and run the Flask app:
   ```bash
   cd "Kruskal_Project"
   python App.py
   ```
   Or:
   ```bash
   cd "Prim's vs Dijkstra"
   python App.py
   ```

3. **Open in Browser:**
   Go to `http://127.0.0.1:5000` to view the interactive visualizer.

## Technologies Used
- **Backend:** Python, Flask
- **Frontend:** HTML5, CSS3 (Modern UI), JavaScript (Vanilla), SVG for graph rendering.
