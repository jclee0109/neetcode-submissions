class Solution:
    def countSubstrings(self, s: str) -> int:
        n = len(s)
        def expand(left, right):
            cnt = 0
            while left >= 0 and right <= n-1:
                if s[left] == s[right]:
                    left -= 1
                    right += 1
                    cnt += 1
                else:
                    break
            
            return cnt

        odd = 0
        even = 0

        for i in range(n):
            odd += expand(i, i)
            even += expand(i, i+1)

        return odd+even
