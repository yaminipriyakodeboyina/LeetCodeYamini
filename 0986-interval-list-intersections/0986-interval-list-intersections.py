class Solution:
    def intervalIntersection(self, firstList: List[List[int]], secondList: List[List[int]]) -> List[List[int]]:
        intervals1 = firstList
        intervals2 = secondList
        l1 = len(intervals1) # [[1, 4], [5, 6], [9, 10]],  # 3
        l2 = len(intervals2) # [[2, 4], [8, 9]] # 2
        if l1==0 or l2 == 0:
            return []
    # 9 <=8<= 10 or 2<=9<=7
        result = [] # [2,4] [5, 6],  [9,9]
        i, j = 0,0 # 0, 0
        while i < l1 and j < l2:  # 
            if (intervals1[i][0] <= intervals2[j][0] <= intervals1[i][1]) or (intervals2[j][0] <= intervals1[i][0] <= intervals2[j][1]):
                maxStart = max(intervals1[i][0], intervals2[j][0])
                minEnd = min(intervals1[i][1], intervals2[j][1])
                result.append([maxStart, minEnd])
            if intervals1[i][1] < intervals2[j][1]: # 10 < 7
                i +=1
            elif intervals1[i][1] > intervals2[j][1]: # 10>7
                j +=1
            else:
                i+=1
                j+=1
        return result

