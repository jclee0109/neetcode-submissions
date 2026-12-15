from functools import cache

class Solution:
    def maxCoins(self, nums: List[int]) -> int:
        @cache
        def dfs(remained:str) -> int:
            if remained == "":
                return 0
            max_val = 0
            remained_nums = remained.split(" ")                
            for i in range(len(remained_nums)):
                left = int(remained_nums[i-1]) if i>=1 else 1
                middle = int(remained_nums[i])
                right = int(remained_nums[i+1]) if i+1<len(remained_nums) else 1

                prod = left*middle*right

                next_str = " ".join(map(str, remained_nums[:i]+remained_nums[i+1:]))
                max_val = max(max_val, prod+dfs(next_str))
            
            return max_val
        
        ans = dfs(" ".join(map(str, nums)))
        return ans