def rotate(arr,n):
    for i in range(n):
        temp=arr[0]
        for j in range(0,len(arr)-1):
            arr[j]=arr[j+1]
        arr[len(arr)-1]=temp

    return arr

print(rotate([1,2,3,4,5],1))



"""Example 1:
Input:
 nums = [1, 2, 3, 4, 5]  
Output:
 [2, 3, 4, 5, 1]  
Explanation:
 Initially, nums = [1, 2, 3, 4, 5]  
Rotating once to the left results in nums = [2, 3, 4, 5, 1].
"""