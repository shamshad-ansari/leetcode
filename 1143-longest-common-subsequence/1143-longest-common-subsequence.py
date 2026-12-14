class Solution:
    def longestCommonSubsequence(self, s: str, t: str) -> int:
        @cache
        def solve(i,j):
            if i >= len(s) or j>= len(t):
                return 0
            if s[i] == t[j]:
                return 1 + solve(i+1,j+1)
            else:
                return max(solve(i+1,j),solve(i,j+1))
        return solve(0,0)
