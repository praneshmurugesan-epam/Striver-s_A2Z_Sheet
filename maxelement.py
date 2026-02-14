def find_max(array):
    if not array:
        return 0
    maximum = array[0]
    for num in array:
        if num >maximum:
            maximum = num
    return maximum

print(find_max([3, 16, 2, 9, 35]))


"""1️⃣ Find Maximum Element

Input: [3, 7, 2, 9, 4]
Output: 9"""