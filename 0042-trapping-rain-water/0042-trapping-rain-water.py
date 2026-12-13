class Solution:
    def trap(self, height: list[int]) -> int:
        n = len(height)

        left = [float('inf')] * n
        left[0] = height[0]
        max_left = height[0]
        for i in range(n):
            max_left = max(max_left, height[i])
            left[i] = max_left
        
        max_right = height[-1]
        right = [float('inf')] * n
        right[-1] = height[-1]
        for i in range(n-1, -1, -1):
            max_right = max(max_right, height[i])
            right[i] = max_right
        
        total = 0
        for i in range(n):
            total += min(left[i], right[i]) - height[i]
        
        return total