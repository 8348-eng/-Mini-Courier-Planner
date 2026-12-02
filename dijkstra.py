
# ==========================================
# MINI-COURIER PLANNER
# MEMBER 2 - PHASE 3
# DIJKSTRA'S SHORTEST PATH ALGORITHM
# ==========================================

import heapq


# STEP 1: CREATE DELIVERY GRAPH

graph = {
    "W": {"A": 3, "B": 6, "E": 4},
    "A": {"W": 3, "B": 4, "C": 7, "E": 10},
    "B": {"W": 6, "A": 4, "C": 2, "D": 9},
    "C": {"A": 7, "B": 2, "D": 6, "F": 5},
    "D": {"B": 9, "C": 6, "F": 4},
    "E": {"W": 4, "A": 10, "F": 2},
    "F": {"E": 2, "C": 5, "D": 4}
}


# STEP 2: DISPLAY DELIVERY GRAPH

def display_graph(graph):

    print("\nDELIVERY GRAPH")
    print("====================")

    for location, neighbours in graph.items():
        print(location, "->", neighbours)


# STEP 3: IMPLEMENT DIJKSTRA'S ALGORITHM

def dijkstra(graph, source, destination):

    # Check whether source and destination exist
    if source not in graph or destination not in graph:
        raise ValueError("Invalid source or destination")

    # Initialize distances as infinity
    distances = {}

    for node in graph:
        distances[node] = float("inf")

    # Distance from source to itself is zero
    distances[source] = 0

    # Store previous nodes for path reconstruction
    previous = {}

    for node in graph:
        previous[node] = None

    # Create minimum priority queue
    priority_queue = [(0, source)]

    while priority_queue:

        # Get node having minimum distance
        current_distance, current_node = heapq.heappop(
            priority_queue
        )

        # Skip outdated entries
        if current_distance > distances[current_node]:
            continue

        # Stop when destination is reached
        if current_node == destination:
            break

        # Explore neighbouring locations
        for neighbour, weight in graph[current_node].items():

            new_distance = current_distance + weight

            # Update if shorter distance is found
            if new_distance < distances[neighbour]:

                distances[neighbour] = new_distance

                previous[neighbour] = current_node

                heapq.heappush(
                    priority_queue,
                    (new_distance, neighbour)
                )

    # STEP 4: CHECK IF DESTINATION IS REACHABLE

    if distances[destination] == float("inf"):
        return [], float("inf")

    # STEP 5: RECONSTRUCT SHORTEST PATH

    path = []

    current = destination

    while current is not None:

        path.append(current)

        current = previous[current]

    # Reverse path to get source-to-destination order
    path.reverse()

    return path, distances[destination]


# STEP 6: MAIN PROGRAM

if __name__ == "__main__":

    print("================================")
    print("     MINI-COURIER PLANNER")
    print("================================")

    # Display graph
    display_graph(graph)

    # Select source and destination
    source = "A"
    destination = "D"

    # Find shortest path
    shortest_path, total_distance = dijkstra(
        graph, source, destination
    )

    # Display result
    print("\nDIJKSTRA'S SHORTEST PATH")
    print("========================")

    print("Source:", source)
    print("Destination:", destination)

    if shortest_path:

        print(
            "Shortest Path:",
            " -> ".join(shortest_path)
        )

        print(
            "Total Distance:",
            total_distance,
            "KM"
        )

    else:

        print("No path exists between these locations.")
