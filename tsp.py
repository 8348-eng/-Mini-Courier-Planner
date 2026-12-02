
# ==========================================
# MINI-COURIER PLANNER
# MEMBER 2 - PHASE 3
# TSP USING NEAREST NEIGHBOUR ALGORITHM
# ==========================================

from dijkstra import graph, dijkstra


def nearest_neighbor_tsp(graph, start, delivery_locations):

    unvisited = list(delivery_locations)
    current = start

    route = [start]
    total_distance = 0

    print("\nDELIVERY LEGS")
    print("========================")

    # Visit the nearest unvisited location
    while unvisited:

        nearest = min(
            unvisited,
            key=lambda location: dijkstra(
                graph, current, location
            )[1]
        )

        # Find shortest path to nearest location
        path, distance = dijkstra(graph, current, nearest)

        print(
            current, "->", nearest,
            "| Path:", " -> ".join(path),
            "| Distance:", distance, "KM"
        )

        total_distance += distance
        route.append(nearest)

        unvisited.remove(nearest)
        current = nearest

    # Return to warehouse
    path, distance = dijkstra(graph, current, start)

    print(
        current, "->", start,
        "| Path:", " -> ".join(path),
        "| Distance:", distance, "KM"
    )

    total_distance += distance
    route.append(start)

    return route, total_distance


# MAIN PROGRAM
if __name__ == "__main__":

    print("================================")
    print("     MINI-COURIER PLANNER")
    print("================================")

    warehouse = "W"

    # Testing with all six delivery locations
    selected_locations = ["A", "B", "C", "D", "E", "F"]

    route, distance = nearest_neighbor_tsp(
        graph, warehouse, selected_locations
    )

    print("\nNEAREST NEIGHBOUR TSP ROUTE")
    print("============================")
    print("Delivery Route:", " -> ".join(route))
    print("Total Route Distance:", distance, "KM")
