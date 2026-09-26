class Solution:
    def numberOfSubarrays(self, nums: List[int], k: int) -> int:



        '''
        2,3,3
        k = 1
        result
        3
        2,3
        3,3
        2,3,3


        2
        2,3

        atmostk


        return atmostk(k) - atmostk(k-1)

        '''

        def atmostkodd(k): # <= k

            window = 0

            left = 0
            result = 0
            for i in range(len(nums)):

                if nums[i] % 2 != 0:
                    window += 1

                while window > k:
                    
                    if nums[left] % 2 != 0:
                        window -= 1
                    left += 1
                
                result += i-left+1
            return result

        return atmostkodd(k) - atmostkodd(k-1)














        # '''
        # 1,2,3,4,5,6

        # 1,2,3,4
        

        # k = 2


        # iterate over nums
        # add number to the window
        # if >k odds
        # increament start and make the window valid
        # capture maxlength for atmostk

        # return atmost(k) - atmost(k-1)
        # '''
        # def atmostk(k1):
        #     result = 0
        #     left = 0
        #     window = 0
        #     for i in range(len(nums)):
        #         if nums[i] % 2 == 1:
        #             window += 1

        #             while window > k1:
        #                 if nums[left] % 2 == 1:
        #                     window -= 1
        #                 left += 1
        #         result += i-left+1
        #     return result 

        # return atmostk(k) - atmostk(k-1)


        