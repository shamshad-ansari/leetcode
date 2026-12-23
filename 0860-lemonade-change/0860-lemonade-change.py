class Solution:
    def lemonadeChange(self, bills: list[int]) -> bool:
        change = defaultdict(int)
        for bill in bills:
            if bill == 5:
                change[5] += 1
            elif bill == 10:
                if change[5] <= 0:
                    return False
                change[5] -= 1
                change[10] += 1
            else: 
                if change[5] <= 0:
                    return False
                if change[10] <= 0 and change[5] < 3:
                    return False 
                if change[10] >= 1:
                    change[10] -= 1
                    change[5] -= 1
                else:
                    change[5] -= 3
        return True