def Bubble_Sort(arr):
    n = len(arr)
    for i in range(n):
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                temp = arr[j]
                arr[j] = arr[j + 1]
                arr[j + 1] = temp
    return arr


def Binary_Search(arr, target):
    low = 0
    high = len(arr) - 1

    while low <= high:
        mid = (low + high)

        if arr[mid] == target:
            return True
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1

    return False


data = []
n = int(input("How many numbers ? "))

for i in range(n):
    num = int(input("Enter number: "))
    data.append(num)

sorted_data = Bubble_Sort(data)
print(sorted_data)

target = int(input("Enter number to search: "))
result = Binary_Search(sorted_data, target)

if result == True:
    print("Found !!")
else:
    print("Not found!!")