
nums = [10, 3, 8, 2, 7, 5]
target = 15

seen = {}

for i in range(len(nums)):

    num = nums[i]

    complement = target - num

    if complement in seen:
        print([seen[complement], i])
        break

    seen[num] = i
