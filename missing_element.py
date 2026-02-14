def missing_element(arr):
    total =sum(arr)
    n=len(arr)+1
    expt_sum= n * (n+1) // 2

    return expt_sum - total

print(missing_element([1,2,4,5]))