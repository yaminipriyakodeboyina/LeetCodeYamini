class Solution:
    def subarraysWithKDistinct(self, nums: List[int], k: int) -> int:


        '''
        1,2,1,3,4,1,1,2

        atmost(k) - atmost(k-1)

        exactly(k)

        atmostk
        iterate thru the array
            if number in set
                calculate no of subarray  and add to result
                and continue
            else add to set
            check if atmost k
            if not shrink
            cal no of subarays and add to result
        return result

        '''


        def atmostK(l):
            window =  defaultdict(int)
            left = 0
            result =0
            for i in range(len(nums)):

                window[nums[i]]+=1
                    

                while len(window) > l:

                    window[nums[left]] -= 1
                    if window[nums[left]] == 0:
                        del window[nums[left]]
                    left+=1
                result += i-left+1
            return result
        
        return atmostK(k) - atmostK(k-1)




        