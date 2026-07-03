class Solution:
    def findMaxLength(self, nums: List[int]) -> int:
        '''
        binary - 1 0

        count 0 and count 1

        0,1,0
        -1,1,-1
        -1,0,-1

        -1-(-1)=0

        tahe 0 as -1
        find max sunbarray that sum = 0
        
        prefix + hashmap

        iterate through nums array
        we check prefix - nums[1] in dict
            cal i-dict[val] get max of max_so_far andi -dict[val]
        we cal the prefix and store in dict dict[prefix] if prefix not in dict
        return result

        1,1,1,0,0,0,1,0,1
        0,1,2,3,4,5,6,7,8
        i = 8
        prefix = 1
        max_so_far = 8 # max(0, 5+1)
        0 -> -1
        1 -> 0
        2 -> 1
        3 -> 2
        

        '''

        prefix_dict = {}

        prefix_dict[0]=-1
        prefix = 0
        max_so_far = 0

        for i in range(len(nums)):
            if nums[i]==1:
                prefix = prefix+nums[i] # prefix-0= u
            else:
                prefix = prefix-1
            if prefix in prefix_dict:
                max_so_far = max(max_so_far, i-prefix_dict[prefix])
            else:
                prefix_dict[prefix] = i
        return max_so_far
        