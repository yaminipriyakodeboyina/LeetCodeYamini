class Solution:
    def numSubarraysWithSum(self, nums: List[int], goal: int) -> int:



        '''
        1,0,1,0,1
        
        int goal. 2

        no of non empty subarrays with sum goal

        atmostk
        '''


        # def atmostk(k):
        #     n = len(nums)
        #     left = 0
        #     total = 0
        #     result = 0
        #     for i in range(n):
        #         total += nums[i]

        #         while left <=i and total > k:
        #             total -= nums[left]
        #             left += 1
        #         result += i-left+1
                
        #     return result
        # return atmostk(goal) - atmostk(goal-1)


        n = len(nums)
        prefix = [nums[0]]

        for i in range(1,n):
            prefix.append(prefix[-1]+nums[i]) 

        compliment = defaultdict(int)
        compliment[0] = 1
        count = 0
        for i in range(n):
            if prefix[i] - goal in compliment:
                count += compliment[prefix[i] - goal]
            compliment[prefix[i]] += 1
        return count

















        

        # '''
        # 1,0,1,0,1


        # do presum
        # along with it cal culate if the need in the dict

        # if yes add the count
        

        # presum - presum_old = goal

        # '''

        # # presum_dict = defaultdict(int)
        # # presum = 0
        # # result = 0
        # # presum_dict[0] = 1
        # # for i in range(len(nums)):
        # #     presum += nums[i]
            
        # #     if presum - goal in presum_dict:
        # #         result += presum_dict[presum - goal]
        # #     presum_dict [presum] += 1
            

        # # return result


        # # def atmostx(x):

        # #     left = 0 
        # #     result = 0
        # #     window= 0
        # #     for i in range(len(nums)):

        # #         window += nums[i]

        # #         while window > x and left <= i:
        # #             window -= nums[left]
        # #             left+=1
        # #         if window <= x:
        # #             result += i-left+1
        # #     return result

        # # return atmostx(goal) - atmostx(goal-1)



        # def atmost(x):

        #     if x < 0:
        #         return 0
            
        #     left = 0
        #     result = 0
        #     total = 0

        #     for i in range(len(nums)):
        #         total += nums[i]

        #         while total > x:
        #             total -= nums[left]
        #             left += 1
        #         result += i-left+1
        #     return result

        # return atmost(goal) - atmost(goal-1)













        # '''
        # iterate through nums
        # add to the total_sum
        # if total_sum > goal
        # make the window valid  or < goal
        # add to result if tota_sum== goal
        # continue adding to window
        # '''
        