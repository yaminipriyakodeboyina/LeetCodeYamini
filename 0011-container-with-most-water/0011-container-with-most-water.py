class Solution:
    def maxArea(self, height: List[int]) -> int:

        '''


        3,1,4,2,1
        left = 0
        right = len(height) - 1

        while left< right:
            if height[left] > height[right]:
                cal max area 
                move right -= 1
            else:
                cal max
                move left

        '''

        left = 0 
        right = len(height) - 1
        result = 0
        while left < right:
            
            if height[left] > height[right]:
                result = max(result, height[right] * (right-left))
                right -= 1
            else:
                result = max(result, height[left] * (right-left))
                left += 1
        return result













        # # left = 0
        # # right = len(height) -1
        # # result = 0
        # # while left < right:
        # #     h = min(height[left],height[right])
        # #     w = right - left
        # #     area = h*w
        # #     result = max(result, area)
        # #     if (height[left] > height[right]):
        # #         right -= 1
        # #     else:
        # #         left +=1
        # # return result

        # left = 0
        # right = len(height)-1

        # result = float("-inf")

        # while left < right:
        #     result = max(result, (right - left) * min(height[left], height[right]))
        #     if height[left] < height[right]:
        #         left += 1
        #     else:
        #         right -= 1
        # return result

        
        
        
        
        
        
        
        
        # # i,j = 0, len(height)-1
        # # maxCalculated = 0
        # # while i<j:
        # #     area = min(height[i],height[j]) * (j-i)
        # #     maxCalculated = max(maxCalculated, area)
        # #     if height[i] < height[j]:
        # #         i= i+1
        # #     else:
        # #         j= j-1
        # # return maxCalculated
                
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        # # f,l=0,len(height)-1
        # # max_area=float("-infinity")
        # # while(f<l):
        # #     max_area= max(min(height[f],height[l])*(l-f), max_area)
        # #     if height[f]>height[l]:
        # #         l=l-1
        # #     else:
        # #         f=f+1
        # # return max_area
                