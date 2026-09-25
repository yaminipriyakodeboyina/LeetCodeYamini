class Solution:
    def characterReplacement(self, s: str, k: int) -> int:


        '''

        AAA. K = 1
        

        BBBBABA
        count
        iterate over the chars
            increase the count
            and save max

            while length of window - max >k:
                shrink to make it valid
            save max
        return max

        Time c : O(n)
        SC O(1)
        aabcbb
        '''
        window = defaultdict(int)
        left = 0
        max_val = 0
        result = 0
        for i in range(len(s)):

            window[s[i]] += 1
            max_val = max(max_val, window[s[i]])
            
            while i-left+1 - max_val > k:
                window[s[left]] -= 1
                left += 1

            result = max(result, i-left+1)
        return result























    #     '''
    #     string s  and interger k


    #     abcaak
    #     1

    # x   a - 1  x
    #     b - 1
    #     c - 1

    #     (right-left+1) - max
    #     3 - 1 > k

    #     a   a   b   c   d   b   c   b
    #     0   1   2   3   4   5   6   7
    #     ''' 

    #     left = 0
    #     result = 0
    #     window = defaultdict(int)
    #     n = len(s)
    #     max_val = 0
    #     for right in range(n):
    #         window[s[right]] += 1
    #         max_val = max(max_val, window[s[right]])

    #         while (right-left+1) - max_val > k:
    #             window[s[left]] -= 1
    #             left += 1
                
    #         result = max(result, right-left+1)
    #     return result









    #     # '''
    #     # BFBNLVUUB
    #     # left = 0
    #     # 3
    #     # max_char = 
    #     # MAX= 2
    #     # B-1
    #     # F-1
    #     # while max-(i-left+1) > k:
    #     #     window[left_char] -= 1
    #     # result = max(result , i-left+1)


    #     # maintain a dict
    #     # iterate over the numbers:
    #     #     add the char to the hashmap
    #     #     calculate the max
    #     #     if (i-left+1)-max > k:
    #     #         decrement from hash map
    #     #         left+=1
    #     #     result = max(result, i-left+1)



    #     # '''

    #     # letter = defaultdict(int)
    #     # max_so_far = 0
    #     # left = 0
    #     # result = 0
    #     # for i in range(len(s)):

    #     #     letter[s[i]] += 1
    #     #     max_so_far = max(max_so_far, letter[s[i]])


    #     #     if (i-left+1) - max_so_far > k:
    #     #         letter[s[left]] -= 1
    #     #         left += 1

    #     #     result = max(result, i-left+1)
    #     # return result

        





























    #     # '''
    #     # aBdhgdB
    #     # k = 
    #     # c = k

    #     # iterate over the string s:
    #     #     change add to the dic
    #     #     find max frequency
    #     #     while end-start+1-max_freq <= k
    #     #         start +=1
    #     #         frq
    #     #     max
    #     # '''
        