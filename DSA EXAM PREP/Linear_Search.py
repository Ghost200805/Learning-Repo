def linear_search(arr, target):
    for i in range(len(arr)):
        if arr[i] == target:
            return i
    return -1


numbers = [14, 27, 3, 89, 42, 19]
target = 42

index = linear_search(numbers, target)

if index != -1:
    print("Element found at index:", index)
else:
    print("Element not found")