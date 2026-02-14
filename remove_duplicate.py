def remove_duplicate(arr):
    result = []
    seen = set()
    for num in arr:
        if num not in seen:
            seen.add(num)
            result.append(num)

    return result
print(remove_duplicate([1,2,2,4,5,7,8,7,8,9]))