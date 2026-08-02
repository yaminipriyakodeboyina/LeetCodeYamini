class Solution:
    def trap(self, height: List[int]) -> int:

        '''
        1,0,2
        0,1,2
        result = 1

        2
        result = 0

        7,3,9,2,1,5
        1+3+2= 6

        left = 0 -7 - 9
        right = 5 - 3 - 9

        maxleft - 7
        maxright - 9
        4+3+4


        len(height) >=3

        left_min_height and right_minheight
        left = 0
        right = len(nums)-1
        while left < right:
            leftmaxheight = min(leftmaxheight, nums[left])
            rightmaxheight = min(rightmaxheight, nums[right])
            area+=min(leftminheighht,rightminheight )-nums[i]
        return area
        O(n)
        '''
        if len(height) < 3:
            return 0
        left = 0
        right = len(height)-1
        max_left_height = 0
        max_right_height = 0
        area = 0
        while left < right:

            max_left_height = max(max_left_height, height[left])
            max_right_height = max(max_right_height, height[right])

            if height[left] < height[right]:
                area += min(max_left_height, max_right_height) - height[left]
                left += 1
            else:
                area += min(max_left_height, max_right_height) - height[right]
                right-=1
        return area

        # [1,0,2]

        # [7,3,9,2,1,5]
        #  0,1,2,3,4,5

        # left    right   nums[left]  nums[right]  max_left_height     max_right_height     area
        #                                             0                   0                   0
        # 0       5       7            5              7                   5                   0
        # 0       4       7            1              7                   5                   4
        # 0       3       7            2              7                   5                   7
        # 0       2       7            9              7                   9                   7
        # 1       2       3            9              7                   9                   11
        # 2       2          