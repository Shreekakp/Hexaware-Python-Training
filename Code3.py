'''def mergesort(arr):
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2

    left = mergesort(arr[:mid])
    right = mergesort(arr[mid:])

    result = []

    while left and right:
        if left[0] < right[0]:
            result.append(left.pop(0))
        else:
            result.append(right.pop(0))

    return result + left + right


arr = [5, 2, 8, 1, 3]
print(mergesort(arr))

def quicksort(arr):
    if len(arr) <= 1:
        return arr

    pivot = arr[-1]

    left = [x for x in arr[:-1] if x <= pivot]
    right = [x for x in arr[:-1] if x > pivot]

    return quicksort(left) + [pivot] + quicksort(right)


arr = [5, 2, 8, 1, 3]
print(quicksort(arr))

def linear_search(ids, target):
    for i in range(len(ids)):
        if ids[i] == target:
            return i
    return -1

ids = [101, 102, 103, 104, 105,
       106, 107, 108, 109]
print(linear_search(ids, 108))
print(linear_search(ids, 999))'''

def binary_search(ids, target):
    low = 0
    high = len(ids) - 1
    while low <= high:
        mid = (low + high) // 2
        if ids[mid] == target:
            return mid
        elif ids[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1

ids = [101, 102, 103, 104, 105,
       106, 107, 108, 109]
print(binary_search(ids, 108))
print(binary_search(ids, 999))

