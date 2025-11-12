def maxslidingwindow( nums, k):
    result = []
    for i in range(len(nums) - k + 1):
        window = nums[i:i+k]
        result.append(max(window))
        return result
    
nums = [1, 3, -1, -3, 5, 3, 6, 7]
k = 3
print(maxslidingwindow(nums, k))