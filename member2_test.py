
# ==========================================
# MINI-COURIER PLANNER
# MEMBER 2 - PHASE 3
# TESTING DIJKSTRA AND TSP
# ==========================================

from dijkstra import graph, dijkstra
from tsp import nearest_neighbor_tsp

print("================================")
print("       MEMBER 2 TESTING")
print("================================")

# TEST 1: DIJKSTRA SHORTEST PATH
print("\nTEST 1: DIJKSTRA ALGORITHM")
print("--------------------------")

path, distance = dijkstra(graph, "A", "D")

print("Path:", " -> ".join(path))
print("Distance:", distance, "KM")

assert path == ["A", "B", "C", "D"]
assert distance == 12

print("Dijkstra Test: PASSED")


# TEST 2: TSP NEAREST NEIGHBOUR
print("\nTEST 2: TSP ALGORITHM")
print("--------------------")

route, total_distance = nearest_neighbor_tsp(
    graph, "W", ["A", "B", "C", "D", "E", "F"]
)

print("\nFinal Route:", " -> ".join(route))
print("Total Distance:", total_distance, "KM")

assert route == ["W", "A", "B", "C", "F", "E", "D", "W"]
assert total_distance == 32

print("TSP Test: PASSED")


# FINAL RESULT
print("\n================================")
print("ALL MEMBER 2 TESTS PASSED!")
print("================================")
