import os
from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

# ---Union-Find (disjoint Set union)---
class DSU:
    def __init__(self, n):
        self.parent = list(range(n))
        self.rank = [0] * n

    def find(self, x):
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, x, y):
        rx, ry = self.find(x), self.find(y)
        if rx == ry:
            return False # already connected, would form a cycle

        # Union by rank
        if self.rank[rx] < self.rank[ry]:
            rx, ry = ry, rx
        self.parent[ry] = rx
        if self.rank[rx] == self.rank[ry]:
            self.rank[rx] += 1
        return True

def kruskal(num_nodes, edges):
    """
    edges: list of {"from": int, "to": int, "weight": float}
    Returns MST edges, total weight, and step-by-step trace.
    """

    sorted_edges = sorted(edges, key=lambda e: e["weight"])
    dsu = DSU(num_nodes)
    mst_edges = []
    total_weight = 0
    steps = []

    for edge in sorted_edges:
        u, v, w = edge["from"], edge["to"], edge["weight"]
        ru, rv = dsu.find(u), dsu.find(v)
        forms_cycle = (ru == rv)

        if not forms_cycle:
            dsu.union(u,v)
            mst_edges.append(edge)
            total_weight += w
            steps.append({
                "edge": edge,
                "action": "accepted",
                "reason": f"Connects components -- added to MST",
                "mst_so_far": [e for e in mst_edges]
            })
        else:
            steps.append({
                "edge": edge,
                "action": "rejected",
                "reason": f"Would form a cycle -- skipped",
                "mst_so_far": [e for e in mst_edges]
            })

    return {
        "mst_edges": mst_edges,
        "total_weight": total_weight,
        "steps": steps,
        "sorted": sorted_edges
    }

@app.route("/")
def index():
    return send_from_directory(".", "index.html")

@app.route("/api/kruskal", methods=["POST"])
def run_kruskal():
    data = request.get_json()
    num_nodes = data.get("num_nodes")
    edges = data.get("edges", [])

    if num_nodes is None or num_nodes < 2:
        return jsonify({"error": "num_nodes must be >=2"}), 400
    if not edges:
        return jsonify({"error": "No edges provided"}), 400

    #validate edges
    for e in edges:
        if not all(k in e for k in ("from", "to", "weight")):
            return jsonify({"error": "Each edge needs 'from', 'to', 'weight'"}), 400
        if e["from"] < 0 or e["to"] < 0 or e["from"] >= num_nodes or e["to"] >= num_nodes:
            return jsonify({"error": f"Node out of range[0,{num_nodes-1}]"}), 400

    result = kruskal(num_nodes, edges)
    return jsonify(result)


@app.route("/api/example", methods=["GET"])
def example():
    """Returns a ready-to-use example graph."""
    return jsonify({
        "num_nodes": 6,
        "node_labels": ["A", "B", "C", "D", "E", "F"],
        "edges": [
            {"from": 0, "to": 1, "weight": 4},
            {"from": 0, "to": 2, "weight": 2},
            {"from": 1, "to": 2, "weight": 1},
            {"from": 1, "to": 3, "weight": 5},
            {"from": 2, "to": 3, "weight": 8},
            {"from": 2, "to": 4, "weight": 10},
            {"from": 3, "to": 4, "weight": 2},
            {"from": 3, "to": 5, "weight": 6},
            {"from": 4, "to": 5, "weight": 3},
        ]
    })


if __name__ == "__main__":
    app.run(debug=True, port=5000)