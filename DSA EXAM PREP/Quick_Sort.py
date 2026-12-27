data = []
n = int(input("How many numbers? "))

for _ in range(n):
    num = int(input("Enter number: "))
    data.append(num)

stack = [(0, len(data) - 1)]
partitions = 0
swaps = 0

while len(stack) > 0:
    low, high = stack.pop()

    if low < high:
        partitions += 1
        pivot = data[high]
        i = low - 1

        for j in range(low, high):
            if data[j] <= pivot:
                i += 1
                temp = data[i]
                data[i] = data[j]
                data[j] = temp
                swaps += 1

        temp = data[i + 1]
        data[i + 1] = data[high]
        data[high] = temp
        swaps += 1

        pivot_index = i + 1

        stack.append((pivot_index + 1, high))
        stack.append((low, pivot_index - 1))

print(data)
print("Number of partitions: ", partitions)
print("Number of swaps: ", swaps)