class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:


        '''
        [1,4] [2,5]
        [1,5]

        "" return ""

        if it empty
            return empty
        sort the interavals with start
        result = [start]
        iterate over the intervals 1, n:

               if start > result[-1]end :
                      append interval to
                else:
                    result.end = max(resuly[-1]end, end)
        return result

        O(nlogn)
        O(1)
        '''

        n = len(intervals)
        if n == 0:
            return []
        
        intervals.sort()
        result = [intervals[0]]
        for i in range(1, n):
            if intervals[i][0] > result[-1][1]:
                result.append(intervals[i]) 
            else:
                result[-1][1] = max(result[-1][1], intervals[i][1])
        return result
        
        
        














        # result = []
        # intervals.sort(key = lambda x:x[0])
        # result = [intervals[0]]
        # n = len(intervals)


        # for i in range(1, len(intervals)):
        #     start, end = intervals[i]
        #     if start > result[-1][1]:
        #         result.append(intervals[i])
        #     else:
        #         result[-1][1] = max(result[-1][1],end)
        # return result
        



        # # if len(intervals) == 1 or len(intervals) == 0:
        # #     return intervals
        # # # sort list with intervals[i][0]
        # # intervals.sort(key = lambda x:x[0]) # n logn
        # # result = [intervals[0]]
        # # # interate and merge
        # # for i in range(1,len(intervals)):   # n
        # #     if result[-1][1] >= intervals[i][0]:
        # #         result[-1][1] = max(result[-1][1],intervals[i][1])
        # #     else:
        # #         result.append(intervals[i])
        # # return result

        # # #total TC nlogn SC O(n)

       
       
       
       
       
       
       
       
       
       
       
       
       
       
       
       
       
       
       
        # # intervals.sort(key=lambda x: x[0])
        # # ans=[intervals[0]]
        # # for i in range(1,len(intervals)):
        # #     # last=ans[-1]
        # #     if ans[-1][1]>=intervals[i][0]:
        # #         if ans[-1][1]<intervals[i][1]:
        # #             ans[-1][1]=intervals[i][1]
        # #     else:
        # #         ans.append(intervals[i])
        # # return ans
                    
        
        
                
        
        
        