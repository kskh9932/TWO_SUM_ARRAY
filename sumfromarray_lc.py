nums = [2,7,11,15]
target = 9

for index, n in enumerate(nums):
    if n >= target:
        continue
    for second in range(0,len(nums)):
        if second == index:
            continue
        if n+nums[second] == target:
            break

print(sorted([index,second]))
        
