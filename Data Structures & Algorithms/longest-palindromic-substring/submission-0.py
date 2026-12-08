class Solution:
    def longestPalindrome(self, s: str) -> str:
        n = len(s)
        max_len = 0
        result = ""

        for i in range(n):
            left, right = i, i
            # s[i] 가 가운데인 palindrome 중 max
            while left >= 0 and right <= n-1:
                if s[left] == s[right]:
                    left -= 1
                    right += 1
                else:
                    break
            
            if right - left - 1 > max_len: # 이번 iteration의 max 결과
                max_len = right-left-1
                result = s[left+1:right]
            
            # s[i], s[i+1]가 가운데인 Palindrom 중 max
            left, right = i, i+1
            print(i)
            while left >= 0 and right <= n-1:
                if s[left] != s[right]:
                    break
                else:
                    left -= 1
                    right += 1
            
            if right - left - 1 > max_len:
                max_len = right-left-1
                result = s[left+1:right]
        
        return result