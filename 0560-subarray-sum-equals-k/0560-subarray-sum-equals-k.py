class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        prefix = defaultdict(int)
        prefix[0] = 1
        cum = 0
        total = 0
        for num in nums:
            cum += num
            prefix[cum] += 1
            req = cum - k
            if req in prefix:
                total += prefix[req]
        return total
