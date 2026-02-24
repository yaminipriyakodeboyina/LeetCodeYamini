class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        if len(intervals) == 1 or len(intervals) == 0:
            return intervals
        # sort list with intervals[i][0]
        intervals.sort(key = lambda x:x[0])
        result = [intervals[0]]
        # interate and merge
        for i in range(1,len(intervals)):
            if result[-1][1] >= intervals[i][0]:
                result[-1][1] = max(result[-1][1],intervals[i][1])
            else:
                result.append(intervals[i])
        return result

       
       
       
       
       
       
       
       
       
       
       
       
       
       
       
       
       
       
       
        # intervals.sort(key=lambda x: x[0])
        # ans=[intervals[0]]
        # for i in range(1,len(intervals)):
        #     # last=ans[-1]
        #     if ans[-1][1]>=intervals[i][0]:
        #         if ans[-1][1]<intervals[i][1]:
        #             ans[-1][1]=intervals[i][1]
        #     else:
        #         ans.append(intervals[i])
        # return ans
                    
        
        
                
        
        
        