
import time
import random
import matplotlib.pyplot as plt
from pathlib import Path
from dijkstra import dijkstra
from tsp import nearest_neighbor_tsp


# Generate a connected graph
def generate_graph(vertices):
    random.seed(42)

    graph = {i: {} for i in range(vertices)}

    # Connect all vertices
    for i in range(vertices - 1):
        weight = random.randint(1, 20)
        graph[i][i + 1] = weight
        graph[i + 1][i] = weight

    # Add extra edges
    for _ in range(vertices * 3):
        u = random.randint(0, vertices - 1)
        v = random.randint(0, vertices - 1)

        if u != v and v not in graph[u]:
            weight = random.randint(1, 20)
            graph[u][v] = weight
            graph[v][u] = weight

    return graph


# Measure Dijkstra execution time
def measure_dijkstra(graph):
    start = time.perf_counter()
    dijkstra(graph, 0, len(graph) - 1)
    return time.perf_counter() - start


# Measure TSP execution time
def measure_tsp(locations):
    graph = {
        "W": {}
    }

    random.seed(42)

    for location in locations:
        graph["W"][location] = random.randint(1, 20)
        graph[location] = {"W": graph["W"][location]}

    # Connect delivery locations with each other
    for i in range(len(locations)):
        for j in range(i + 1, len(locations)):
            weight = random.randint(1, 20)
            graph[locations[i]][locations[j]] = weight
            graph[locations[j]][locations[i]] = weight

    start = time.perf_counter()

    # Suppress the route details during performance testing
    import contextlib
    import io

    with contextlib.redirect_stdout(io.StringIO()):
        nearest_neighbor_tsp(graph, "W", locations)

    return time.perf_counter() - start


# Dijkstra performance tests
sizes = [10, 100, 500, 1000]
dijkstra_times = []
vertex_counts = []
edge_counts = []

print("================================")
print("DIJKSTRA PERFORMANCE TESTING")
print("================================")

for size in sizes:
    graph = generate_graph(size)

    execution_time = measure_dijkstra(graph)
    edges = sum(len(neighbors) for neighbors in graph.values()) // 2

    dijkstra_times.append(execution_time)
    vertex_counts.append(size)
    edge_counts.append(edges)

    print(f"Vertices: {size}")
    print(f"Edges: {edges}")
    print(f"Dijkstra Time: {execution_time:.6f} seconds")
    print("-----------------------------")


# TSP performance tests
tsp_sizes = [10, 20, 30, 40]
tsp_times = []

print("\n================================")
print("TSP PERFORMANCE TESTING")
print("================================")

for size in tsp_sizes:
    locations = [f"L{i}" for i in range(size)]

    execution_time = measure_tsp(locations)
    tsp_times.append(execution_time)

    print(f"Delivery Locations: {size}")
    print(f"TSP Time: {execution_time:.6f} seconds")
    print("-----------------------------")


# Save Dijkstra performance graph
plt.figure(figsize=(8, 5))
plt.plot(vertex_counts, dijkstra_times, marker="o")
plt.xlabel("Number of Vertices")
plt.ylabel("Execution Time (seconds)")
plt.title("Dijkstra Algorithm Performance")
plt.grid(True)
plt.savefig(Path(__file__).resolve().parent / "dijkstra_performance.png")
plt.show()


# Save graph growth chart
plt.figure(figsize=(8, 5))
plt.plot(vertex_counts, edge_counts, marker="o")
plt.xlabel("Number of Vertices")
plt.ylabel("Number of Edges")
plt.title("Graph Size Growth")
plt.grid(True)
plt.savefig(Path(__file__).resolve().parent / "graph_growth.png")
plt.show()


# Save TSP performance graph
plt.figure(figsize=(8, 5))
plt.plot(tsp_sizes, tsp_times, marker="o")
plt.xlabel("Number of Delivery Locations")
plt.ylabel("Execution Time (seconds)")
plt.title("Nearest Neighbor TSP Performance")
plt.grid(True)
plt.savefig(Path(__file__).resolve().parent / "tsp_performance.png")
plt.show()


print("\n================================")
print("PERFORMANCE TESTING COMPLETED!")
print("All performance graphs saved.")
print("================================")
