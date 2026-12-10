class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        # n^2 풀이법
        n = len(nums)
        dp = [0]*n
        dp[0] = 1
        
        for i in range(1, n):
            flag = False
            max_len = 0
            for j in range(i-1, -1, -1):
                if nums[j] < nums[i]:
                    max_len = max(dp[j], max_len)
                    flag=True
                elif nums[j] == nums[i]:
                    dp[i] = dp[j]
                    flag=True
                    break
            if flag:
                dp[i] = max_len + 1
            else:
                dp[i] = 1
                
        return max(dp)
