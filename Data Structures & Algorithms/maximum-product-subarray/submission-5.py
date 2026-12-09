class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        n = len(nums)
        dp_max = [0]*n
        dp_min = [0]*n

        dp_max[0], dp_min[0] = nums[0], nums[0]
        max_prod = -float('inf')
        max_prod = max(max(max_prod, dp_max[0]), dp_min[0])
        
        for i in range(1,n):
            dp_max[i] = max(max(nums[i], dp_max[i-1]*nums[i]), dp_min[i-1]*nums[i])
            dp_min[i] = min(min(nums[i], dp_max[i-1]*nums[i]), dp_min[i-1]*nums[i])

            max_prod = max(max(max_prod, dp_max[i]), dp_min[i])

        return max_prod