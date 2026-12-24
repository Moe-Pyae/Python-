nums = [2,4,6,8,10,12,14,16,18,20]

target = 12

left = 0
right = len(nums) - 1
# found = False
while left <= right:
    mid = (left + right) // 2    
    
    # 0/0 + 1 /0 + 2/3/4/5

    mid_value = nums[mid]
    if mid_value == target:
        print(f"Target found at index {mid}")
        # found = True
        break
    elif mid_value < target:
        left = mid +1
    else:
        right = mid -1