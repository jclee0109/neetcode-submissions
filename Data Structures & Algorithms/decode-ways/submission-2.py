class Solution:
    def numDecodings(self, s: str) -> int:
        n = len(s)
        dp = [0]*(n)

        if s[-1] == "0":
            dp[-1] = 0
        else:
            dp[-1] = 1
        decode_set = set()

        for i in range(1, 27):
            decode_set.add(str(i))

        for i in range(n-2, -1, -1):
            if s[i] == "0": # 0으로는 시작할 수 없음
                dp[i] = 0
            
            if s[i] in decode_set:
                dp[i] += dp[i+1]
            
            if s[i:i+2] in decode_set:
                if i == n-2:
                    dp[i] += 1
                else:
                    dp[i] += dp[i+2]
        
        return dp[0]