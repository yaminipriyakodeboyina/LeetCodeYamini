class Solution:
    def minAvailableDuration(self, slots1: List[List[int]], slots2: List[List[int]], duration: int) -> List[int]:

        i,j = 0,0
        if len(slots1) == 0 or len(slots2) == 0:
            return []
        slots1.sort()
        slots2.sort()

        while i < len(slots1) and j < len(slots2):
            max_start = max(slots1[i][0],slots2[j][0])
            min_end = min(slots1[i][1],slots2[j][1])

            
            if min_end - max_start >= duration:
                return [max_start, max_start+duration]
            if slots1[i][1] < slots2[j][1]:
                i+=1
            else:
                j+=1
        return []
        