def move_duplicates(arr):
    arr.sort()
    left=1
    for right in range(1,len(arr)):
        if arr[right]!=arr[left-1]:
            arr[left] = arr[right]
            left+=1
    return arr[:left]
print(move_duplicates([3,6,6,4,3,6,7]))

