class Solution:
    def maximumUnits(self, boxTypes: List[List[int]], truckSize: int) -> int:
        boxTypes=sorted(boxTypes,key=lambda x:x[1],reverse= True)
        ans = 0
        i = 0
        while truckSize > 0 and i < len(boxTypes):
            x = boxTypes[i][0]
            y = boxTypes[i][1]
            if truckSize - x >= 0:
                truckSize -= x
                ans = ans + x*y
            else:
                ans = ans + (truckSize * y)
                truckSize = 0  
            i += 1
        
        return ans
    
    
    
