class Solution:
    def maxDistance(self, position: List[int], m: int) -> int:






        def canPosition(mid):

            ball = 1
            prev = position[0]

            for i in range(1,len(position)):
                current = position[i]
                if current - prev >= mid:
                    ball += 1
                    prev = current
                    if ball >= m:
                        return True
            return False


        position.sort()
        left = 1

        right = position[-1]-position[0]

        
        while left < right:
            mid = ((left+right)//2)+1

            if canPosition(mid):
                left = mid
            else:
                right = mid - 1
        return right


        '''
        x-y

        maximize the minimum

        left = 0
        right = n/(m-2)

        while left < right
        .mid = let+right//2 +1

        if feasible
            left = mid
        else:
            right = mid-1
        return right
        '''
        
        
        
        # '''
        # given
        # m balls
        # n empty bucktes
        # if m > n:

        # minimum |x-y|. -> max

        # left = 0
        # right = n-1


        # mid = (left+right)//2

        # if minimum_magnetic[mid] > minimum_magnetic[mid+1]:

        #     right=mid
        # else:
        #     left = mid+1

        # return left


        # while i< n:

        #     ball+=1
        #     i+=mid
        # return ball >= m

        


        # '''
        