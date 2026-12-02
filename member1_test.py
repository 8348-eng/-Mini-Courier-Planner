
# member1_test.py

from data import parcels, BAG_CAPACITY
from sorting import merge_sort
from knapsack import knapsack


print("\n========== MINI COURIER PLANNER ==========")

# PART 1: Sorting
print("\n========== PARCEL PRIORITIZATION ==========")

sorted_parcels = merge_sort(parcels)

for parcel in sorted_parcels:
    print(
        parcel["id"],
        "| Priority:", parcel["priority"],
        "| Deadline:", parcel["deadline"],
        "| Weight:", parcel["weight"], "KG"
    )


# PART 2: Knapsack
print("\n========== OPTIMAL BOX FILLING ==========")

selected, max_value, total_weight = knapsack(
    sorted_parcels,
    BAG_CAPACITY
)

print("Bag Capacity:", BAG_CAPACITY, "KG")

print("\nSelected Parcels:")

for parcel in selected:
    print(
        parcel["id"],
        "| Customer:", parcel["customer"],
        "| Weight:", parcel["weight"], "KG",
        "| Value:", parcel["value"]
    )

print("\nTotal Weight:", total_weight, "KG")
print("Maximum Delivery Value:", max_value)

print("\n========== MEMBER 1 TASK COMPLETED ==========")
