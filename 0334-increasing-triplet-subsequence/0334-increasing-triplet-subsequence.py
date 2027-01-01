class Solution:
    def increasingTriplet(self, nums: list[int]) -> bool:
        n = len(nums)
        prefix = [float('inf')] * n
        postfix = [float('-inf')] * n

        pre = float('inf')
        for i, num in enumerate(nums):
            pre = min(pre, num)
            prefix[i] = pre
        

        post = float('-inf')
        for i in range(n-1,-1,-1):
            num = nums[i]
            post = max(num, post)
            postfix[i] = post
        
        for i, num in enumerate(nums):
            if prefix[i] < num < postfix[i]:
                return True
        
        return False