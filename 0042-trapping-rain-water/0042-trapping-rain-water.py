class Solution:
    def trap(self, height: List[int]) -> int:
        '''
        left =0
        right = len(hright)-1
        maxleft = 0
        maxright = 0
        result = 0
        while left < right:
            if height[left] < height[right]:
                maxleft = max(maxleft, height[left])
                result += maxleft - height[left]
            else:
                maxright = max(maxright, height[right])
                result += maxright-height[right]
        return result
        '''

        left =0
        right = len(height)-1
        maxleft = 0
        maxright = 0
        result = 0
        while left < right:
            if height[left] < height[right]:
                maxleft = max(maxleft, height[left])
                result += maxleft - height[left]
                left += 1
            else:
                maxright = max(maxright, height[right])
                result += maxright - height[right]
                right -= 1
        return result




        # '''
        # l*b
        # l = 0
        # b = 1
        # left = 0
        # right = len(height)
        # maxLeft = maxRight = 0
        # while left < right:
        #     if height[left] > height[right]:
        #         maxleft =  max(maxLeft, height[left])
        #         ans = ans + (maxleft - hight[left])
        #         left +=1
        #     else:
        #         maxRight = max(maxRight, height[i])
        #         ans += maxRight- height[right]
        #         right -1
        # return ans
        # '''
        # ans = 0
        # left = 0 # 0
        # right = len(height)-1 # 11
        # maxLeft = maxRight = 0 
        # while left < right: # 4 < 7
        #     if height[left] < height[right]: # 0 < 3
        #         maxLeft = max(maxLeft, height[left]) # 2
        #         ans += maxLeft - height[left] # 
        #         left += 1 # 4
        #     else:
        #         maxRight = max(maxRight, height[right]) # 2
        #         ans += maxRight - height[right] # 1
        #         right -= 1 # 8
        # return ans # 6


        # left = 0
        # right = len(height)-1
        # left_max_height = 0
        # right_max_height = 0
        # result =0
        # while left < right:
        #     if height[left] < height[right]:
        #         left_max_height = max(left_max_height, height[left])
        #         result += left_max_height-height[left]
        #         left += 1
        #     else:
        #         right_max_height = max(right_max_height, height[right])
        #         result += right_max_height- height[right]
        #         right -= 1
        # return result

        