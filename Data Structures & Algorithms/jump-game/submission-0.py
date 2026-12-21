class Solution:
    def canJump(self, nums: List[int]) -> bool:
        n = len(nums)
        dp = [0]*n # 가장 최근에 True인 idx

        dp[-1] = n-1

        for i in range(n-2, -1, -1):
            if nums[i] + i >= dp[i+1]: # 
                dp[i] = i
            else:
                dp[i] = dp[i+1]

        return dp[0] == 0

