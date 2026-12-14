class Solution:
    def permute(self, nums: list[int]) -> list[list[int]]:
        path = []
        result = []
        visited = set()
        def backtrack():
            if len(path) == len(nums):
                result.append(path[::])
                return
            
            for i, num in enumerate(nums):
                if num not in visited:
                    path.append(num)
                    visited.add(num)

                    backtrack()
                    path.pop()
                    visited.remove(num)

        backtrack()
        return result