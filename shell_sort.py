def shell_sort(elements):
    distance = len(elements) // 2
    while distance > 0:
        for i in range(distance, len(elements)):
            temp = elements[i]
            j = i
# Sort the sub list for this distance
            while j>= distance and elements[j - distance] > temp:
                list[j] = elements[j - distance]
                j = j - distance
            list[j] = temp
# Reduce the distance for the next element
        distance = distance // 2
    return elements

list = [25,21,22,24,23,27,26]
print(f"LIST: {list}")
sorted = shell_sort(list)
print(f"SORTED: {sorted}") 