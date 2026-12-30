import bubble_sort_function

def interpolation_search(list, x):
    idx0 = 0
    idxn = (len(list) - 1)
    while idx0 <= idxn and x >= list[idx0] and x <= list[idxn]:
        # Find the mid point
        mid = idx0 + int(((float(idxn - idx0)/(list[idxn] - list[idx0])) * (x - list[idx0])))

        # Compare the value at mid point with search value
        if list[mid] == x:
            return True
        if list[mid] < x:
            idx0 = mid + 1
    return False

list = [12,33,11,99,22,55,90]
print(f"ORIGINAL LIST: {list}")
sorted_list = bubble_sort_function.bubble_sort(list)
print(f"SORTED LIST: {sorted_list}")
print(interpolation_search(list, 12))
print(interpolation_search(list, 91))