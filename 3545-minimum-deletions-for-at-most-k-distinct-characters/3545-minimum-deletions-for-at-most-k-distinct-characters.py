class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        count = Counter(s)
        if len(count) <= k:
            return 0
        count = dict(sorted(count.items(), key = lambda x: x[1]))
        n = 0
        i = len(count) - k
        for key, item in count.items():
            n += item
            i -= 1
            if i == 0:
                return n