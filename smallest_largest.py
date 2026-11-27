def stats(nums):
    if not nums:
        return None
    smallest = nums[0]
    largest = nums[0]
    total = 0
    count = 0

    for num in nums:
        if num < smallest:
            smallest = num
        elif num > largest:
            largest = num

        total += num
        count += 1
       # average = total/ len(nums)
        average = round(total / count,2)
    return (smallest, largest, average)
print(stats([4, 9, 2, 7]))
print(stats([-3, -1, -2]))   
print(stats([]) )          #  → None

# print(stats[5])





