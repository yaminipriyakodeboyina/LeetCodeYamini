class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        # a + b + c = 0
        # a + b = -c
        #  sort the nums. 
        # loop through all elements
            # set -nums[i] as target   
            # call two sum with two ponters to find the other elements, i
            #  avoid duplicates by ignoring duplicate  elements

        def twoSum(i, target):
            left = i+1
            right = len(numsSorted)-1
            while left < right:
                s = numsSorted[left] + numsSorted[right]
                if s == target:
                    result.append([numsSorted[i], numsSorted[left], numsSorted[right]])
                    left += 1
                    right -= 1
                    while left < right and numsSorted[left] == numsSorted[left-1]:
                            left += 1
                    
                elif s < target:
                    left += 1
                else:
                    right -= 1
        
        numsSorted = sorted(nums)
        result = []
        i=0
        while i < len(numsSorted):
            # print(numsSorted)
            target = -1*numsSorted[i]
            if numsSorted[i] <= 0:
                twoSum(i, target)
            i += 1
            while i < len(numsSorted) and numsSorted[i-1] == numsSorted[i]:
                i+=1
        return result

        

       
       
       
       
       
       
       
       
       
       
       
       
       
       
       
       
       
#         def twoSunm(nlist, target):
            
            
            
            
            
            
            
            
            
            
            
            
            
            
            
            
            
            
            
#             # a+b = target
          
          
          
          
          
          
          
          
          
          
          
          
          
          
          
#             # d ={}
#             result = set()
#             for i in range(len(nlist)):
#                 if nlist[i] in d:
#                     result.add(nlist[i], nlist[d[nlist[i]]])
#                 if target - nlist[i] not in d: 
#                     d[target - nlist[i]] = i
#             result 









        
#         # nums.sort()
#         # result =[]
#         # for i in range(len(nums)):
#         #     if nums[i]>0 or (i>0 and nums[i] ==nums[i-1]):
#         #         continue;
#         #     lo,hi = i+1, len(nums)-1
            
#         #     while lo<hi:
#         #         calSum = nums[lo]+ nums[hi]+ nums[i]
#         #         if calSum > 0:
#         #             hi = hi - 1
#         #         elif calSum < 0:
#         #             lo = lo + 1
#         #         else:
#         #             result.append([nums[i],nums[lo], nums[hi]])
#         #             lo = lo+1
#         #             while lo < hi and nums[lo] == nums[lo -1] :
#         #                 lo = lo + 1
#         # return result
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
# #         nums.sort()
# #         tsl=[]
# #         for i in range(0,len(nums)):
    
# #             if nums[i]>0 or i>0 and nums[i]== nums[i-1]:
# #                 continue
# #             f,l=i+1,len(nums)-1
# #             while(f<l):
# #                 sum=nums[i]+nums[f]+nums[l]
                    
# #                 if sum>0:
# #                     l =l-1
# #                 elif sum < 0:
# #                     f=f+1
# #                 else:
# #                     tsl.append([nums[i],nums[f],nums[l]])
# #                     f=f+1
# #                     while nums[f] == nums[f-1] and f<l:
# #                         f=f+1
# #         return tsl
                    
