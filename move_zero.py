def move_zero(arr):
    left = 0

    for right in range(len(arr)):
        if arr[right] != 0:
            arr[left], arr[right] = arr[right], arr[left]
            left += 1

    return arr

print(move_zero([1,2,3,0,0,4,5]))