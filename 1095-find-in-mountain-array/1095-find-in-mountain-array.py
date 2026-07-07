# """
# This is MountainArray's API interface.
# You should not implement it, or speculate about its implementation
# """
#class MountainArray:
#    def get(self, index: int) -> int:
#    def length(self) -> int:

class Solution:
    def findInMountainArray(self, target: int, mountainArr: 'MountainArray') -> int:

        def findPeek():

            left = 0 
            right = mountainArr.length()-1

            while left < right:
                mid = (left+right)//2

                if mountainArr.get(mid) < mountainArr.get(mid+1):
                    left = mid+1
                else:
                    right = mid

            return left, mountainArr.get(left)

        def findleft(peek_index):
            left = 0 
            right= peek_index

            while left <= right:
                mid = (left+right)//2
                if target == mountainArr.get(mid):
                    return mid
                elif mountainArr.get(mid) > target:
                    right = mid-1
                else:
                    left = mid+1
            return -1

        def findright(peek_index):
            left = peek_index
            right= mountainArr.length()-1

            while left <= right:
                mid = (left+right)//2
                if target == mountainArr.get(mid):
                    return mid
                elif mountainArr.get(mid) < target:
                    right = mid-1
                else:
                    left = mid+1
            return -1 
            


        peek_index, peek = findPeek()
        print(peek)
        if peek == target:
            return peek_index
        left = findleft(peek_index)
        if left != -1:
            return left
        right = findright(peek_index)
        return right
        


        