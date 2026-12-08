class Solution:
    def rob(self, nums: List[int]) -> int:
        n = len(nums)

        if n == 1:
            return nums[0]
        
        dp = [[0]*n for _ in range(2)] #dp[0] : 0을 안썼을때 최대값, dp[1] : 0을 썼을때 최대값
        dp[0][0] = 0
        dp[1][0] = nums[0]

        dp[0][1] = nums[1]
        dp[1][1] = nums[0]

        for i in range(2, n):
            dp[0][i] = max(dp[0][i-1], dp[0][i-2]+nums[i])

            if i == n-1:
                continue
            dp[1][i] = max(dp[1][i-1], dp[1][i-2]+nums[i])
        
        return max(dp[0][-1], dp[1][-2])