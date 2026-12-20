nums = [3,3]
target = 6
found = False

for i in range(0,len(nums)):
    for j in range(0,len(nums)):
        if i == j:
            continue
        if nums[i]+nums[j]==target:
            print([int(i),int(j)])
            found = True
            break
    if found:
        break
    
        


