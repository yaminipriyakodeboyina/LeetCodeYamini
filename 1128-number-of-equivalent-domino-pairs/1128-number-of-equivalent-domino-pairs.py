class Solution:
    def numEquivDominoPairs(self, dominoes: List[List[int]]) -> int:
        nums = [0]*100
        ret = 0
        for d in dominoes:
            x= d[0]
            y= d[1]
            if y>x:
                x,y =y,x
            s = (x*10)+y
            ret = ret + nums[s]
            nums[s] += 1
        return ret


        