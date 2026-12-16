
nums = [4, 6, 3, 7]
target = 10

for i in range(len(nums)):
    for j in range(i + 1, len(nums)):
        if nums[i] + nums[j] == target:
            print("Indices:", i, j)
