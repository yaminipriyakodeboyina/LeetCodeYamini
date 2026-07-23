class Solution:
    def compress(self, chars: List[str]) -> int:


        i = 0

        r= 0
        n = len(chars)
        s = chars
        while i < n:
            j = i

            while j < len(s) and s[i]==s[j]:
                j+=1
            
            l = j-i

            s[r] = s[i]
            r=r+1
            if l >= 2:
                w = list(str(l))
                for c in w:
                    s[r] = c
                    r+=1
            i = j
        return r
        




        # '''
        # chars - contains characters
        # s = 2b2c3
        # a,a,b,b,b,c,d,d,d,d

        # a,2,b,
        # count = 1
        # iterate the write pointer
        # if nums[i] != nums[j]:
        #     if count > 1:
        #         nums[i] = str(count)
        #         i+=1
        #         nums[i] = nums[j]
        #         i+=1
        #         count = 1
        # elif j!=0:
        #     count += 1


        # '''
        # i = 0
        # j = 0
        # count = 0
        # nums = chars
        # while j < len(nums):
        #     if nums[i] == nums[j]:
        #         count+=1
        #     else:
        #         print(count)
        #         if count > 1:
        #             while count > 0:
        #                 mod = count %10
        #                 i+=1
        #                 nums[i]=chr(mod)
        #                 count = count // 10
        #         i+=1
        #         nums[i] = nums[j]
        #         count = 1
        #     j+=1
        # return i+1
        