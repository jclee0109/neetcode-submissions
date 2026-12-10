from functools import cache

class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        n = len(nums)
        cur = 0
        total = sum(nums)
        if total%2 != 0:
            return False            
        target = total // 2

        @cache
        def dfs(cur, i):
            if i >= n:
                return False
            
            if cur == target:
                return True

            if cur > target:
                return False

            cur += nums[i]
            if dfs(cur, i+1):
                return True
            cur -= nums[i]
            if dfs(cur, i+1):
                return True
            
            return False
        
        return dfs(0, 0)