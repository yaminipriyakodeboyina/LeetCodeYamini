class Solution:
    def maxNumberOfApples(self, weight: List[int]) -> int:
        weight = sorted(weight)
        target = 5000
        num =0
        for w in weight:
            if target - w >= 0:
                num +=1 
            else:
                break
        return num
        