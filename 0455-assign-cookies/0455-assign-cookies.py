class Solution:
    def findContentChildren(self, g: List[int], s: List[int]) -> int:

        g.sort() # 1,2,3
        s.sort() # 1,1
        i,j = 0,0 
        
        count = 0 # 1

        while i < len(g) and j < len(s): # 1, 2
            if g[i] <= s[j]: # 1<=1
                i+=1 # 
                j+=1
                count+=1
            else:
                j+=1

        return count

        