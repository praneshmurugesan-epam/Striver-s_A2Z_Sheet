def second_largest(arr):
    if len(arr) < 2:
        return None

    first_max = float('-inf')
    second_max = float('-inf')
    for i in range(0,len(arr)):
        if arr[i] > first_max:
            second_max=first_max
            first_max=arr[i]
        if first_max > arr[i] > second_max:
            second_max=arr[i]
    return second_max

print(second_largest([32,2,3,322222,12]))
