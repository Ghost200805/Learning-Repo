data = [28, 17, 44, 5, 10, 81, 11]

partitions = 0
comparisons = 0

def merge_sort(arr):
    global partitions, comparisons

    if len(arr) <= 1:
        return arr

    partitions += 1
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])

    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        comparisons += 1
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    return result + left[i:] + right[j:]


sorted_data = merge_sort(data)
print(sorted_data)
print("Number of partitions:", partitions)
print("Number of comparisons:", comparisons)