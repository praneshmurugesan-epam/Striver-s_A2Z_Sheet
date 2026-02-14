def find_min(arr):
    if not arr:
        return None
    min_value = arr[0]
    for num in arr:
        if num < min_value:
            min_value = num
    return min_value

print(find_min([1,32,432,-1]))