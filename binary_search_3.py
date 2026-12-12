
def find_first(nums, target):
    low = 0
    high = len(nums) - 1
    result = -1

    while low <= high:
        mid = (low + high) // 2

        if nums[mid] == target:
            result = mid
            high = mid - 1  

        elif nums[mid] < target:
            low = mid + 1

        else:
            high = mid - 1

    return result


def find_last(nums, target):
    low = 0
    high = len(nums) - 1
    result = -1

    while low <= high:
        mid = (low + high) // 2

        if nums[mid] == target:
            result = mid
            low = mid + 1  

        elif nums[mid] < target:
            low = mid + 1

        else:
            high = mid - 1

    return result


nums = [5, 7, 7, 7, 8, 8, 10]
target = 7

first = find_first(nums, target)
last = find_last(nums, target)

print([first, last])
