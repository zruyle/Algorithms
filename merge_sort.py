def merge_sort(elements):
    #Base condition to break the recursion
    if len(elements) <= 1:
        return elements
    mid = len(elements) // 2    # Split the list in half
    left = elements[:mid]
    right = elements[mid:]

    merge_sort(left)    # Sort the left half
    merge_sort(right)   # Sort the right half

    a, b, c = 0,0,0
    # Merge the two halves
    while a < len(left) and b < len(right):
        if left[a] < right[b]:
            elements[c] = left[a]
            a += 1
        else:
            elements[c] = right[b]
            b += 1
        c += 1

    # If there are remaining elements in the left half
    while a < len(left):
        elements[c] = left[a]
        a += 1
        c += 1
    # If there are remaining elements in the right half
    while b < len(right):
        elements[c] = right[b]
        b += 1
        c += 1
    return elements

list = [25,21,22,24,23,27,26]
print(f"LIST: {list}")
sorted = merge_sort(list)
print(f"SORTED: {sorted}")