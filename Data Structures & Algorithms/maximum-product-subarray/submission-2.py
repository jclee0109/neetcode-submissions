class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        max_prod = -float('inf')

        dp = [[0]*len(nums) for _ in range(3)]
        # dp[0] 는 새로 시작하는 값 (나부터 시작)
        # dp[1] 은 기존 arr에서의 최대값 (양수) 무조건 dp[i]를 포함한다고 가정
        # dp[2] 는 기존 arr에서의 최대값 (음수)

        if nums[0] > 0:
            dp[0][0] = nums[0]
            
        elif nums[0] == 0:
            dp[0][0], dp[1][0] = 0, 0
        else:
            dp[0][0] = -float('inf')
            dp[1][0] = nums[0]
        
        max_prod = max(max(max_prod, dp[0][0]), dp[1][0])
        
        for i in range(1, len(nums)):
            if nums[i] == 0:
                dp[0][i], dp[1][i] = 0,0
            elif nums[i] > 0:
                dp[0][i] = max(dp[0][i-1]*nums[i], nums[i])
                dp[1][i] = dp[1][i-1]*nums[i]
            else:
                dp[0][i] = dp[1][i-1]*nums[i]
                dp[1][i] = min(dp[0][i-1]*nums[i], nums[i])

            max_prod = max(max(max_prod, dp[0][i]), dp[1][i])
        
        return max_prod