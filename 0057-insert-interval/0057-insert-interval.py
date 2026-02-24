class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        
        def compare(input):
            if result[-1][1] >= input[0]:
                print("entered")
                result[-1][1] = max(result[-1][1],input[1])
                print(input,result[-1])
            else:
                result.append(input)

        if len(intervals) == 0:
            return [newInterval]
        if newInterval[0] <= intervals[0][0]:
            result = [newInterval]
            merged = True
        else:
            result = [intervals[0]]
        # interate and merge
        merged = False
        for i in range(0,len(intervals)):
            if intervals[i][0] > newInterval[0]:
                merged = True
                compare(newInterval)
            compare(intervals[i])
        if not merged:
            compare(newInterval)
        return result
        
        
        
        
        
        
        
        # for i in range(len(intervals)):
        #     if intervals[i][1] < newInterval[0] :
        #         continue
        #     elif intervals[i][0] <= newInterval[0] and intervals[i][1] >= newInterval[0]:
        #         intervals[i][1] = max(intervals[i][1], newInterval[1])
        #         return intervals
        #     elif intervals[i][0] <= newInterval[1] and intervals[i][1] >= newInterval[1]:
        #         intervals[i][0] = min(interval[i][0], newInterval[0])
        #         return intervals
        #     elif intervals[i][0] > newInterval[1]:
        #         intervals.insert(i, newInterval)
        #         return intervals

