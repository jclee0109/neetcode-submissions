class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        total = sum(nums) # O(n)
        n = len(nums)

        if -total > target or target > total:
            return 0

        dp = [[0]*(2*total+1) for _ in range(n)] # i:row; using until the nums[:i+1]
        for i in range(n):
            for j in range(2*total+1):
                if i == 0:
                    if j-total == nums[0]:
                        dp[i][j] += 1
                    if j-total == -nums[0]:
                        dp[i][j] += 1
                    continue
                
                if j-nums[i] < 0:
                    dp[i][j] = dp[i-1][j+nums[i]]
                elif j+nums[i] >=  2*total+1:
                    dp[i][j] = dp[i-1][j-nums[i]]
                else:  
                    dp[i][j] = dp[i-1][j+nums[i]] + dp[i-1][j-nums[i]]


        # idx : -total ~ total -> target + total (actual idx)
        return dp[-1][target+total]

