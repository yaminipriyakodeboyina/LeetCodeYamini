class Solution:
    def trap(self, height: List[int]) -> int:


        left_max_height = 0
        right_max_height = 0
        left, right = 0, len(height)-1
        area = 0
        while left < right:

            if height[left] < height[right]:
                left_max_height = max(height[left], left_max_height)
                area += left_max_height - height[left]
                left+=1
            else:
                right_max_height = max(height[right], right_max_height)
                area += right_max_height - height[right]
                right-=1
        return area





        