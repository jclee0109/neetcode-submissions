from functools import cache

class Solution:
    def maxCoins(self, nums: List[int]) -> int:
        nums = [1] + nums + [1]

        @cache
        def dfs(left:int, right:int)->int:
            if left > right:
                return 0
            
            max_coins = 0

            for k in range(left, right+1):
                left_coins = dfs(left, k-1)
                right_coins = dfs(k+1, right)

                last_coin = (
                    nums[left-1]*
                    nums[k]*
                    nums[right+1]
                )

                max_coins = max(
                    max_coins,
                    left_coins + right_coins + last_coin
                )
            
            return max_coins
        
        return dfs(1, len(nums)-2)