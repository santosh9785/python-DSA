numbers = [1, 3, 4, 6, 8]
target = 10
left = 0
right = len(numbers) - 1
while left < right:
    n = numbers[left] + numbers[right]
    if n == target:
        print("pairs are:", numbers[left] , numbers[right])
        break
    elif n<target:
        left += 1
    else:
         right-=1
else:
    print("pairs not possible")
    
    



