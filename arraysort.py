#manual sorting
def ArraySort(arr):
    for i in range(len(arr)-1):
        current=arr[i]
        for j in range(i+1, len(arr)):
            nxt=arr[j]
            if current > nxt:
                arr[i], arr[j] = arr[j], arr[i]
                current = arr[i]
    return arr

print(ArraySort([1,323,24,123,5,52]))


