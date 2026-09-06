class Solution:
    def minWindow(self, s: str, t: str) -> str:

        '''
        t - abc
        kkkakkkkckkkbkcba

        iterate over the t:
            cal counters for t
            needed unique

        iterate over the s:
            if char in t_dict:
                window
                window == needed
                have -= 1

                while have == 0:
                    store best length in result
                    decrement window 
                    lfet+=1
                    if window != needed:
                        have += 1
        return s[bestl:bestr+1]
                    
        time complexity: O(n) 
        space complexity: O(n)

        '''

        needed = defaultdict(int)
        window = defaultdict(int)

        for char in t:
            needed[char] += 1

        have = len(needed)
        left = 0
        best_min = float("inf")
        best = [None , None]

        for i in range(len(s)):

            if s[i] in needed:
                window[s[i]] += 1
                if window[s[i]] == needed[s[i]]:
                    have -= 1
                while have == 0:
                    if best_min > i - left + 1:
                        best_min = i - left + 1
                        best = [left , i]
                    
                    if s[left] in needed:
                        window[s[left]] -= 1 
                        if window[s[left]] < needed[s[left]]:
                            have += 1
                    left += 1
        return s[best[0]:best[1]+1] if best_min != float("inf") else ""



            





        