from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import sys
import time
import os

app = Flask(__name__)
CORS(app)

# ══════════════════════════════════════════════
#  DIJKSTRA'S ALGORITHM  (shortest paths)
# ══════════════════════════════════════════════
class DijkstraGraph:
    def __init__(self, vertices):
        self.V = vertices
        self.graph = [[0]*vertices for _ in range(vertices)]

    def minDistance(self, dist, sptSet):
        min_val = 1e7
        min_index = -1
        for v in range(self.V):
            if dist[v] < min_val and not sptSet[v]:
                min_val = dist[v]
                min_index = v
        return min_index

    def dijkstra(self, src):
        dist = [1e7] * self.V
        dist[src] = 0
        sptSet = [False] * self.V
        steps = []
        parent = [-1] * self.V

        for _ in range(self.V):
            u = self.minDistance(dist, sptSet)
            if u == -1:
                break
            sptSet[u] = True

            step_updates = []
            for v in range(self.V):
                if (self.graph[u][v] > 0 and not sptSet[v]
                        and dist[v] > dist[u] + self.graph[u][v]):
                    old = dist[v]
                    dist[v] = dist[u] + self.graph[u][v]
                    parent[v] = u
                    step_updates.append({
                        "vertex": v,
                        "old_dist": old if old < 1e7 else None,
                        "new_dist": dist[v],
                        "via": u
                    })

            steps.append({
                "visited": u,
                "dist_snapshot": [d if d < 1e7 else None for d in dist],
                "updates": step_updates
            })

        # Build paths
        paths = {}
        for v in range(self.V):
            if dist[v] < 1e7:
                path, node = [], v
                while node != -1:
                    path.append(node)
                    node = parent[node]
                paths[v] = list(reversed(path))
            else:
                paths[v] = []

        return {
            "distances": [d if d < 1e7 else None for d in dist],
            "paths": paths,
            "steps": steps,
            "source": src
        }


# ══════════════════════════════════════════════
#  PRIM'S ALGORITHM  (MST)
# ══════════════════════════════════════════════
class PrimGraph:
    def __init__(self, vertices):
        self.V = vertices
        self.graph = [[0]*vertices for _ in range(vertices)]

    def minKey(self, key, mstSet):
        min_val = sys.maxsize
        min_index = -1
        for v in range(self.V):
            if key[v] < min_val and not mstSet[v]:
                min_val = key[v]
                min_index = v
        return min_index

    def primMST(self):
        key = [sys.maxsize] * self.V
        parent = [None] * self.V
        key[0] = 0
        mstSet = [False] * self.V
        parent[0] = -1
        steps = []

        for _ in range(self.V):
            u = self.minKey(key, mstSet)
            if u == -1:
                break
            mstSet[u] = True

            step_updates = []
            for v in range(self.V):
                if (self.graph[u][v] > 0 and not mstSet[v]
                        and key[v] > self.graph[u][v]):
                    old_key = key[v]
                    key[v] = self.graph[u][v]
                    parent[v] = u
                    step_updates.append({
                        "vertex": v,
                        "old_key": old_key if old_key < sys.maxsize else None,
                        "new_key": key[v],
                        "parent": u
                    })

            steps.append({
                "added": u,
                "key_snapshot": [k if k < sys.maxsize else None for k in key],
                "updates": step_updates
            })

        mst_edges = []
        total_weight = 0
        for i in range(1, self.V):
            if parent[i] is not None and parent[i] != -1:
                w = self.graph[parent[i]][i]
                mst_edges.append({"from": parent[i], "to": i, "weight": w})
                total_weight += w

        return {
            "mst_edges": mst_edges,
            "total_weight": total_weight,
            "parent": parent,
            "steps": steps
        }


# ═══════════════════════════════════════════
#  ROUTES
# ═══════════════════════════════════════════

def parse_request(data):
    if not data:
        return None, "No data provided"
    num_nodes = data.get("num_nodes", 0)
    matrix = data.get("matrix", [])
    
    if not matrix or len(matrix) != num_nodes:
        return None, f"Invalid matrix size. Expected {num_nodes}x{num_nodes}."
    
    # Ensure all values are numbers
    try:
        cleaned_matrix = [[float(val) for val in row] for row in matrix]
        return num_nodes, cleaned_matrix
    except (ValueError, TypeError):
        return None, "Matrix contains non-numeric values."


@app.route("/")
def index():
    return send_from_directory(".", "index.html")


@app.route("/api/dijkstra", methods=["POST"])
def run_dijkstra():
    data = request.get_json()
    n, matrix = parse_request(data)
    if matrix is None:
        return jsonify({"error": n}), 400
    src = int(data.get("source", 0))
    if src < 0 or src >= n:
        return jsonify({"error": "Source node out of range"}), 400

    t0 = time.perf_counter()
    g = DijkstraGraph(n)
    g.graph = matrix
    result = g.dijkstra(src)
    result["runtime_ms"] = round((time.perf_counter() - t0) * 1000, 4)
    return jsonify(result)


@app.route("/api/prim", methods=["POST"])
def run_prim():
    data = request.get_json()
    n, matrix = parse_request(data)
    if matrix is None:
        return jsonify({"error": n}), 400

    t0 = time.perf_counter()
    g = PrimGraph(n)
    g.graph = matrix
    result = g.primMST()
    result["runtime_ms"] = round((time.perf_counter() - t0) * 1000, 4)
    return jsonify(result)


@app.route("/api/compare", methods=["POST"])
def compare():
    data = request.get_json()
    n, matrix = parse_request(data)
    if matrix is None:
        return jsonify({"error": n}), 400
    src = int(data.get("source", 0))

    # Dijkstra
    t0 = time.perf_counter()
    dg = DijkstraGraph(n)
    dg.graph = [row[:] for row in matrix]
    d_result = dg.dijkstra(src)
    d_result["runtime_ms"] = round((time.perf_counter() - t0) * 1000, 4)

    # Prim
    t0 = time.perf_counter()
    pg = PrimGraph(n)
    pg.graph = [row[:] for row in matrix]
    p_result = pg.primMST()
    p_result["runtime_ms"] = round((time.perf_counter() - t0) * 1000, 4)

    # Edge overlap analysis
    dijkstra_tree_edges = set()
    for v, path in d_result["paths"].items():
        for i in range(len(path) - 1):
            u, w = path[i], path[i+1]
            dijkstra_tree_edges.add((min(u,w), max(u,w)))

    prim_edges = set()
    for e in p_result["mst_edges"]:
        prim_edges.add((min(e["from"],e["to"]), max(e["from"],e["to"])))

    shared = dijkstra_tree_edges & prim_edges
    only_dijkstra = dijkstra_tree_edges - prim_edges
    only_prim = prim_edges - dijkstra_tree_edges

    comparison = {
        "dijkstra": d_result,
        "prim": p_result,
        "overlap": {
            "shared_edges": [list(e) for e in shared],
            "only_in_dijkstra": [list(e) for e in only_dijkstra],
            "only_in_prim": [list(e) for e in only_prim],
            "shared_count": len(shared),
            "total_dijkstra_edges": len(dijkstra_tree_edges),
            "total_prim_edges": len(prim_edges),
        },
        "analysis": {
            "dijkstra_purpose": "Shortest path from source to all vertices",
            "prim_purpose": "Minimum Spanning Tree (minimum total edge weight)",
            "dijkstra_total_path_cost": sum(d for d in d_result["distances"] if d is not None),
            "prim_total_mst_weight": p_result["total_weight"],
            "dijkstra_steps": len(d_result["steps"]),
            "prim_steps": len(p_result["steps"]),
            "time_complexity": {
                "dijkstra": "O(V²) adjacency matrix",
                "prim": "O(V²) adjacency matrix"
            }
        }
    }
    return jsonify(comparison)


@app.route("/api/example", methods=["GET"])
def example():
    return jsonify({
        "num_nodes": 6,
        "node_labels": ["A","B","C","D","E","G"],
        "matrix": [
            [0, 1, 12, 0, 0, 6],
            [1, 0, 7, 0, 0, 0],
            [12, 7, 0, 10, 8, 3],
            [0, 0, 10, 0, 0, 0],
            [0, 0, 8, 0, 0, 0],
            [6, 0, 3, 0, 0, 0]
        ]
    })


if __name__ == "__main__":
    app.run(debug=True, port=5000)