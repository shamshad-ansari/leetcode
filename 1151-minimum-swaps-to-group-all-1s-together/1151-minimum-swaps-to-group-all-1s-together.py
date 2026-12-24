class Solution:
    def minSwaps(self, data: list[int]) -> int:
        countOnes = data.count(1)
        l = 0
        n = len(data)
        ans = float('inf')
        zeros = 0
        for r, num in enumerate(data):
            if num == 0:
                zeros += 1
            if r - l + 1 > countOnes:
                if data[l] == 0:
                    zeros -= 1
                l += 1
            if r - l + 1 == countOnes:
                ans = min(ans, zeros)
        return ans