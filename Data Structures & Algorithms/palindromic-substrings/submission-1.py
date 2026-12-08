class Solution:
    def countSubstrings(self, s: str) -> int:
        n = len(s)
        def expand(left, right):
            result = []
            while left >= 0 and right <= n-1:
                if s[left] == s[right]:
                    left -= 1
                    right += 1
                    result.append(s[left+1:right])
                else:
                    break
            
            return result

        odd_len_p = []
        even_len_p = []

        for i in range(n):
            odd_len_p.extend(expand(i, i))

            even = expand(i, i+1)
            if even:
                even_len_p.extend(even)

        return len(odd_len_p) + len(even_len_p)
