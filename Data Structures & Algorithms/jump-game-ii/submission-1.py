class Solution:
    def jump(self, nums: List[int]) -> int:
        n = len(nums)
        dp = [0]*n

        dp[-1] = 0
        for i in range(n-2, -1, -1):
            print(i)
            min_val = float('inf')
            for j in range(1, nums[i]+1):
                if i+j >= n:
                    continue
                min_val = min(min_val, dp[i+j])
            
            dp[i] = min_val+1
        
        print(dp)
        return dp[0]