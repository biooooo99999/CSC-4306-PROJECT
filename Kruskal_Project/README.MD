# Kruskal's MST Visualizer

Interactive visualizer for Kruskal's Minimum Spanning Tree algorithm.
Python (Flask) backend + HTML/CSS/JS frontend.

## Setup

### 1. Install Python dependencies
```bash
pip install -r requirements.txt
```

### 2. Start the Flask backend
```bash
python app.py
```
The server starts at **http://localhost:5000**

### 3. Open the frontend
Open `index.html` in your browser (double-click or use a local server).

---

## API Endpoints

### `POST /api/kruskal`
Run Kruskal's algorithm on a graph.

**Request body:**
```json
{
  "num_nodes": 6,
  "edges": [
    { "from": 0, "to": 1, "weight": 4 },
    { "from": 0, "to": 2, "weight": 2 }
  ]
}
```

**Response:**
```json
{
  "mst_edges": [...],
  "total_weight": 12,
  "sorted_edges": [...],
  "steps": [
    {
      "edge": { "from": 1, "to": 2, "weight": 1 },
      "action": "accepted",
      "reason": "Connects components — added to MST",
      "mst_so_far": [...]
    }
  ]
}
```

### `GET /api/example`
Returns a built-in 6-node example graph.

---

## How Kruskal's Algorithm Works

1. **Sort** all edges by weight (ascending)
2. **Initialize** a Disjoint Set Union (DSU) structure — each node is its own component
3. **For each edge** (in sorted order):
   - If the two endpoints are in **different components** → add to MST, union them
   - If they are in the **same component** → skip (would form a cycle)
4. **Stop** when MST has `n-1` edges

**Time complexity:** O(E log E) — dominated by sorting
**Space complexity:** O(V + E)