class Solution:
    def characterReplacement(self, s: str, k: int) -> int:

        '''
        BFBNLVUUB
        left = 0
        3
        max_char = 
        MAX= 2
        B-1
        F-1
        while max-(i-left+1) > k:
            window[left_char] -= 1
        result = max(result , i-left+1)


        maintain a dict
        iterate over the numbers:
            add the char to the hashmap
            calculate the max
            if (i-left+1)-max > k:
                decrement from hash map
                left+=1
            result = max(result, i-left+1)



        '''

        letter = defaultdict(int)
        max_so_far = 0
        left = 0
        result = 0
        for i in range(len(s)):

            letter[s[i]] += 1
            max_so_far = max(max_so_far, letter[s[i]])


            if (i-left+1) - max_so_far > k:
                letter[s[left]] -= 1
                left += 1

            result = max(result, i-left+1)
        return result

        





























        '''
        aBdhgdB
        k = 
        c = k

        iterate over the string s:
            change add to the dic
            find max frequency
            while end-start+1-max_freq <= k
                start +=1
                frq
            max
        '''
        