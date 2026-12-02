
# sorting.py

PRIORITY_ORDER = {
    "High": 1,
    "Medium": 2,
    "Low": 3
}


def merge_sort(parcels):

    if len(parcels) <= 1:
        return parcels

    mid = len(parcels) // 2

    left = merge_sort(parcels[:mid])
    right = merge_sort(parcels[mid:])

    return merge(left, right)


def merge(left, right):

    result = []
    i = 0
    j = 0

    while i < len(left) and j < len(right):

        key_left = (
            PRIORITY_ORDER[left[i]["priority"]],
            left[i]["deadline"]
        )

        key_right = (
            PRIORITY_ORDER[right[j]["priority"]],
            right[j]["deadline"]
        )

        if key_left <= key_right:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])

    return result
