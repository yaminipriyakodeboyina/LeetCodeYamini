class Solution:
    def trap(self, height: List[int]) -> int:


        '''
        2,1,3
        result 1

        left max = 2 
        right = 3
        2-1 *1
        time complexity  - O(n)
        space complexity - O(1)
        '''
        n = len(height)
        left_max = 0
        right_max = 0

        left = 0
        right = len(height) - 1
        result = 0
        while left < right:

            if height[left] < height[right]:
                left_max = max(height[left], left_max)
                result += (left_max - height[left])
                left += 1
            else:
                right_max = max(height[right], right_max)
                result += (right_max - height[right])
                right -= 1
        return result













        # left_max_height = 0
        # right_max_height = 0
        # left, right = 0, len(height)-1
        # area = 0
        # while left < right:

        #     if height[left] < height[right]:
        #         left_max_height = max(height[left], left_max_height)
        #         area += left_max_height - height[left]
        #         left+=1
        #     else:
        #         right_max_height = max(height[right], right_max_height)
        #         area += right_max_height - height[right]
        #         right-=1
        # return area





        