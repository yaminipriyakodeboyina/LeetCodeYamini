class Solution:
    def balancedString(self, s: str) -> int:


        '''
        n/4

        n should be divisible by 4 or else return 0

        char -> n/4

        QQER

        iterate over each char and count
            count > n/4
                store teh char

        remove the substring with char
         mini substing with chars

         iterate over the chars
            if increase the window
                window[char] == needed
                    remaining += 1
            while remaining ==0"
                shrink get the smaller substring
        return the length 0

        TC O(n)
        SC O(1)
        '''
        
        n = len(s)

        if n % 4 != 0:
            return 0

        target = n//4

        count = Counter(s)
        needed = defaultdict(int)
        
        for char in count:
            if count[char] > target:
                needed[char] = count[char]-target
        window = defaultdict(int)
        left = 0
        remaining = len(needed)
        result = float("inf")
        for i in range(n):

            if s[i] in needed:
                window[s[i]] += 1
                if window[s[i]] == needed[s[i]]:
                    remaining -= 1

                while remaining == 0:
                    result = min(result, i-left+1)
                    if s[left] in window:
                        window[s[left]] -= 1
                        if window[s[left]] < needed[s[left]]:
                            remaining += 1
                    left += 1

        return result if result != float("inf") else 0


            
















        # '''
        # n % 4 != 0:
        # return False
        
        
        # qeqq
        # qwer


        # qwerqwerqeqe

        # n/4  = 4/4 = 1

    
        # q-1 correct
        # w-1 correct
        # e-2 

        

        # n = len(s)
        # '''

        # '''
        # qwerqwerqqee
        # qwerqwerqwre. 12/4 = 3
        # q- count  4
        # w count 2
        # e count 4
        # r count 2
        # n/4
        # qe

        # iterate and count the no of q, w, e, r
        # add to a extra string which have more thean reqeuired

        # we need minimum substring which hold eacact no of chars in extra
        # use sliding window
        # iterate over original string
        # expand the window 
        # increment start to have the window to satisfly needed chars and count
        # decrement start to make it invalid and also cal min_length (like min window substring)
        # return min_length

        # '''
        




        # '''
        # if n%4 != 0:
        #     return 0

        # need = n/4

        # cal no of occurences of each char

        # extras dict

        # finding minimum widow with every element in extras dict

        # have 
        # and window dict

        # increment if the value in extras in the window or else continue
        # if window == extra dict
        #     nead+=1

        # while need == len(extras)"
        #     cal minimum resulty
        #     decrement left
        #     decremt the value in window if th elment in extras
        #     if window char is less than needed
        #     decremt need

        




        # aba - cbe
        # '''


        # n = len(s)

        # if n % 4 != 0:
        #     return 0

        # char_dict = defaultdict(int)

        # for char in s:
        #     char_dict[char] += 1

        # extra_char = defaultdict(int)

        # for char in char_dict:
        #     if char_dict[char] > n//4:
        #         extra_char[char] = char_dict[char] - n//4
        # if len(extra_char) == 0:
        #     return 0
        # result = float("inf")
        # window = defaultdict(int) 
        # need = 0
        # left = 0

        # for i in range(n):

        #     if s[i] in extra_char:

        #         window[s[i]] += 1

        #         if window[s[i]] == extra_char[s[i]]:
        #             need += 1
                
        #         while need == len(extra_char):
        #             result = min(result, i-left+1)
        #             if s[left] in extra_char:
        #                 window[s[left]] -= 1

        #                 if window[s[left]] < extra_char[s[left]]:
        #                     need -= 1

        #             left += 1
        # return result if result != float("inf") else 0




                


        
