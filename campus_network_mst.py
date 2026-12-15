"""
University Campus Network Optimizer (Minimum Spanning Tree)
-----------------------------------------------------------
Determines the lowest-cost fiber/cable layout connecting all campus buildings
using both Kruskal's algorithm (Disjoint Set Union) and Prim's algorithm (Min-Heap).
"""

import heapq

# ---------------------------------------------------------------------------
# Campus Topology: (Source Building, Target Building, Installation Cost)
# ---------------------------------------------------------------------------
CAMPUS_NODES = ["Admin", "Library", "Engineering", "Science", "Dorms", "Cafeteria"]

LINK_OPTIONS = [
    ("Admin", "Library", 2),
    ("Science", "Dorms", 2),
    ("Library", "Engineering", 3),
    ("Engineering", "Science", 4),
    ("Dorms", "Cafeteria", 4),
    ("Admin", "Engineering", 5),
    ("Science", "Cafeteria", 5),
    ("Library", "Science", 6),
    ("Engineering", "Dorms", 6),
    ("Admin", "Cafeteria", 7),
    ("Library", "Cafeteria", 8),
]


# ---------------------------------------------------------------------------
# Disjoint Set Union (Union-Find) for Cycle Detection
# ---------------------------------------------------------------------------
class DisjointSet:
    def __init__(self, elements):
        self.root_map = {node: node for node in elements}

    def find_root(self, node):
        while self.root_map[node] != node:
            self.root_map[node] = self.root_map[self.root_map[node]]
            node = self.root_map[node]
        return node

    def merge_sets(self, node_u, node_v):
        root_u = self.find_root(node_u)
        root_v = self.find_root(node_v)
        if root_u == root_v:
            return False
        self.root_map[root_u] = root_v
        return True


# ---------------------------------------------------------------------------
# Kruskal's MST Implementation
# ---------------------------------------------------------------------------
def compute_mst_kruskal(nodes, links):
    dsu = DisjointSet(nodes)
    selected_links = []
    min_total_cost = 0

    sorted_links = sorted(links, key=lambda edge: edge[2])
    for src, dst, weight in sorted_links:
        if dsu.merge_sets(src, dst):
            selected_links.append((src, dst, weight))
            min_total_cost += weight
            if len(selected_links) == len(nodes) - 1:
                break

    return selected_links, min_total_cost


# ---------------------------------------------------------------------------
# Prim's MST Implementation
# ---------------------------------------------------------------------------
def compute_mst_prim(nodes, links, initial_node=None):
    adj_list = {node: [] for node in nodes}
    for src, dst, weight in links:
        adj_list[src].append((weight, src, dst))
        adj_list[dst].append((weight, dst, src))

    start_node = initial_node or nodes[0]
    connected = {start_node}
    priority_queue = list(adj_list[start_node])
    heapq.heapify(priority_queue)

    selected_links = []
    min_total_cost = 0

    while priority_queue and len(connected) < len(nodes):
        weight, src, dst = heapq.heappop(priority_queue)
        if dst in connected:
            continue

        connected.add(dst)
        selected_links.append((src, dst, weight))
        min_total_cost += weight

        for neighbor_edge in adj_list[dst]:
            if neighbor_edge[2] not in connected:
                heapq.heappush(priority_queue, neighbor_edge)

    return selected_links, min_total_cost


# ---------------------------------------------------------------------------
# Reporting & Execution
# ---------------------------------------------------------------------------
def display_plan(algorithm_label, links, total_cost):
    print(f"\n--- {algorithm_label} Optimal Cabling Plan ---")
    for src, dst, weight in links:
        print(f"  {src:12s} <--> {dst:12s} | Cost: {weight}")
    print(f"  Total Links Installed : {len(links)}")
    print(f"  Minimum Total Cost    : {total_cost}")


def run_planner():
    kruskal_links, kruskal_cost = compute_mst_kruskal(CAMPUS_NODES, LINK_OPTIONS)
    prim_links, prim_cost = compute_mst_prim(CAMPUS_NODES, LINK_OPTIONS)

    display_plan("Kruskal's Algorithm", kruskal_links, kruskal_cost)
    display_plan("Prim's Algorithm", prim_links, prim_cost)

    is_consistent = (kruskal_cost == prim_cost)
    print(f"\nVerification: Both MST algorithms yield identical optimal cost -> {is_consistent}")


if __name__ == "__main__":
    run_planner()
