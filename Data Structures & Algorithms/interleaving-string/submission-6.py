from functools import cache

class Solution:
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:
        @cache
        def dfs(s1_i, s2_i) -> bool:
            s3_i = s1_i + s2_i
            if s3_i > len(s3):
                return False

            if s3_i == len(s3):
                if s1_i == len(s1) and s2_i == len(s2):
                    return True
                else:
                    return False
            
            if s1_i == len(s1):
                if s2_i >= len(s2) or s3[s3_i] != s2[s2_i]:
                    return False
                
                return dfs(s1_i, s2_i+1)
            
            if s2_i == len(s2):
                if s1_i >= len(s1) or s3[s3_i] != s1[s1_i]:
                    return False
                
                return dfs(s1_i+1, s2_i)

            if s3[s3_i] != s1[s1_i] and s3[s3_i] != s2[s2_i]:
                return False
            
            if s3[s3_i] == s1[s1_i]:
                if dfs(s1_i+1, s2_i):
                    return True
            
            if s3[s3_i] == s2[s2_i]:
                if dfs(s1_i, s2_i+1):
                    return True
            
            return False
        return dfs(0,0)
