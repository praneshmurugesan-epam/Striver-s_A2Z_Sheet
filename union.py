def union(a,b):
    seen = set()
    for num in a:
        if num not in seen:
            seen.add(num)
    for num in b:
        if num not in seen:
            seen.add(num)
    result = list(seen)
    result.sort()
    return result

print(union([1,2,3,4],[89,6,4,8]))