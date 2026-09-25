class Solution:
    def minWindow(self, s: str, t: str) -> str:


        '''
        t is inclused in the window

        return ""

        iterate over the t:
            get the dict

        needed dict

        remaining = len(needed)

        iterate over the s:
            if char in needed:
                increasthe char in window
                == 
                    remaining -=1
            ehile rwmaining == 0:
                shrink
                and cal min
        tc O(m+n)
        sc O(m)

        '''

        needed = defaultdict(int)

        for char in t:
            needed[char] += 1

        remaining = len(needed)

        s_len = len(s)
        window = defaultdict(int)
        min_result = float("inf")
        result = []
        left = 0
        for i in range(s_len):
            
            if s[i] in needed:
                window[s[i]] += 1
                if window[s[i]] == needed[s[i]]:
                    remaining -= 1

            while remaining == 0:
                substring = i-left+1
                if min_result > substring:
                    min_result = substring
                    result = [left, i]
                if s[left] in window:
                    window[s[left]] -= 1
                    if window[s[left]] < needed[s[left]]:
                        remaining += 1
                left += 1
        
        if min_result == float("inf"):
            return ""
        else:
            left, right = result[0], result[1]
            return s[left: right+1]





















        # '''
        # t - abc
        # kkkakkkkckkkbkcba

        # iterate over the t:
        #     cal counters for t
        #     needed unique

        # iterate over the s:
        #     if char in t_dict:
        #         window
        #         window == needed
        #         have -= 1

        #         while have == 0:
        #             store best length in result
        #             decrement window 
        #             lfet+=1
        #             if window != needed:
        #                 have += 1
        # return s[bestl:bestr+1]
                    
        # time complexity: O(n) 
        # space complexity: O(n)

        # '''

        # needed = defaultdict(int)
        # window = defaultdict(int)

        # for char in t:
        #     needed[char] += 1

        # have = len(needed)
        # left = 0
        # best_min = float("inf")
        # best = [None , None]

        # for i in range(len(s)):

        #     if s[i] in needed:
        #         window[s[i]] += 1
        #         if window[s[i]] == needed[s[i]]:
        #             have -= 1
        #         while have == 0:
        #             if best_min > i - left + 1:
        #                 best_min = i - left + 1
        #                 best = [left , i]
                    
        #             if s[left] in needed:
        #                 window[s[left]] -= 1 
        #                 if window[s[left]] < needed[s[left]]:
        #                     have += 1
        #             left += 1
        # return s[best[0]:best[1]+1] if best_min != float("inf") else ""



            





        