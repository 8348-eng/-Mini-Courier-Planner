
# ==========================================
# MINI-COURIER PLANNER
# FINAL INTEGRATED PROJECT
# MEMBERS 1 AND 2
# ==========================================

# MEMBER 1: DATA, MERGE SORT AND KNAPSACK
from data import parcels, BAG_CAPACITY
from sorting import merge_sort
from knapsack import knapsack

# MEMBER 2: DIJKSTRA AND TSP
from dijkstra import graph, dijkstra
from tsp import nearest_neighbor_tsp


def main():

    print("\n======================================")
    print("       MINI-COURIER PLANNER")
    print("         INTEGRATED SYSTEM")
    print("======================================")

    # ----------------------------------
    # STEP 1: DISPLAY PARCEL INFORMATION
    # ----------------------------------

    print("\nSTEP 1: PARCEL PRIORITIZATION")
    print("--------------------------------------")

    sorted_parcels = merge_sort(parcels)

    for parcel in sorted_parcels:
        print(
            parcel["id"],
            "| Customer:", parcel["customer"],
            "| Priority:", parcel["priority"],
            "| Deadline:", parcel["deadline"],
            "| Weight:", parcel["weight"], "KG"
        )

    # ----------------------------------
    # STEP 2: OPTIMAL PARCEL SELECTION
    # ----------------------------------

    print("\nSTEP 2: KNAPSACK OPTIMIZATION")
    print("--------------------------------------")

    selected, max_value, total_weight = knapsack(
        sorted_parcels,
        BAG_CAPACITY
    )

    print("\nSelected Parcels:")

    for parcel in selected:
        print(
            parcel["id"],
            "| Customer:", parcel["customer"],
            "| Location:", parcel["location"],
            "| Weight:", parcel["weight"], "KG",
            "| Value:", parcel["value"]
        )

    print("\nTotal Weight:", total_weight, "KG")
    print("Bag Capacity:", BAG_CAPACITY, "KG")
    print("Maximum Delivery Value:", max_value)

    # ----------------------------------
    # STEP 3: DIJKSTRA SHORTEST PATH
    # ----------------------------------

    print("\nSTEP 3: DIJKSTRA SHORTEST PATH")
    print("--------------------------------------")

    warehouse = "W"

    first_location = selected[0]["location"]

    path, distance = dijkstra(
        graph,
        warehouse,
        first_location
    )

    print("Starting Point:", warehouse)
    print("First Delivery:", first_location)
    print("Shortest Path:", " -> ".join(path))
    print("Distance:", distance, "KM")

    # ----------------------------------
    # STEP 4: TSP DELIVERY ROUTE
    # ----------------------------------

    print("\nSTEP 4: OPTIMIZED DELIVERY ROUTE")
    print("--------------------------------------")

    selected_locations = [
        parcel["location"] for parcel in selected
    ]

    route, total_distance = nearest_neighbor_tsp(
        graph,
        warehouse,
        selected_locations
    )

    print("\nFINAL DELIVERY ROUTE")
    print("--------------------------------------")

    print("Route:", " -> ".join(route))
    print("Total Distance:", total_distance, "KM")

    # ----------------------------------
    # FINAL SUMMARY
    # ----------------------------------

    print("\n======================================")
    print("       FINAL PROJECT SUMMARY")
    print("======================================")

    print("Total Parcels Available:", len(parcels))
    print("Parcels Selected:", len(selected))
    print("Total Weight:", total_weight, "KG")
    print("Maximum Delivery Value:", max_value)
    print("Total Delivery Distance:", total_distance, "KM")

    print("\nALL ALGORITHMS EXECUTED SUCCESSFULLY!")

    print("======================================")


if __name__ == "__main__":
    main()
