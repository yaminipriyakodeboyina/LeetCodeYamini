class Solution:
    def minWindow(self, s: str, t: str) -> str:

        '''
        SLIDING WINDOW
        list of 26 alpohs
        def compare(alphat,alphas):
            for char in t:
                if char.islower() and alphat[ord[char]-ord['a']] >  alphas[ord[char]-ord['a']]
                    return true
                if char.isupper() and alphat[26+ord[char]-ord['A']] >  alphas[26+ord[char]-ord['A']]
                    return true
            return false

        def equal(alphat,alphas):
            for char in t:
                if char.islower() and alphat[ord[char]-ord['a']] !=  alphas[ord[char]-ord['a']]
                    return false
                if char.isupper() and alphat[26+ord[char]-ord['A']] !=  alphas[26+ord[char]-ord['A']]
                    return false
            return true
                




        alphat = [0]*52
        alphas = [0]*52
        for char in t:
            if char.islower():
                alphat[ord[char]-ord['a']] += 1
            if char.isupper():
                alphat[26+ord[char]-ord['A']] += 1
        
        left = 0
        right =0
        result = None

        while right < len(s):
            char = s[right]
            if s[right].isupper():
                alphas[26+ord[s[right]]-ord['A']] += 1
            if s[right].islower():
                alphas[ord[s[right]]-ord['a']] += 1
            while compare(alphat, alphas):
                if s[left].isupper():
                    alphas[26+ord[s[left]]-ord['A']] -= 1
                if s[left].islower():
                    alphas[ord[s[left]]-ord['a']] -= 1
            if equal(alphat, alphas):
                if right-left < len(result)-1:
                    result = s[left:right+1]

            right+=1
        return result




        '''
        

        # def needsDecrement(alphat,alphas):
        #     for char in t:
        #         if char.islower() and alphas[ord(char)-ord('a')] >  alphat[ord(char)-ord('a')]:
        #             return True
        #         if char.isupper() and alphas[26+ord(char)-ord('A')] >  alphat[26+ord(char)-ord('A')]:
        #             return True
        #     return False

        # def equal(alphat,alphas):
        #     for char in t:
        #         if char.islower() and alphat[ord(char)-ord('a')] <  alphas[ord(char)-ord('a')]:
        #             return False
        #         if char.isupper() and alphat[26+ord(char)-ord('A')] <  alphas[26+ord(char)-ord('A')]:
        #             return False
        #     return True
                
        # if len(t) == 0:
        # #     return None
        # # alphat = [0]*52
        # # alphas = [0]*52
        # # for char in t:
        # #     if char.islower():
        # #         alphat[ord(char)-ord('a')] += 1
        # #     if char.isupper():
        # #         alphat[ord(char)-ord('A')+26] += 1
        
        # # left = 0
        # # right =0
        # # result = ""
        # # resultL = float("inf")

        # # while right < len(s):
        # #     if s[right].isupper():
        # #         alphas[26+ord(s[right])-ord('A')] += 1
        # #     if s[right].islower():
        # #         alphas[ord(s[right])-ord('a')] += 1
        # #     while needsDecrement(alphat, alphas) or (left< right and s[left] not in t):
        # #         if s[left].isupper():
        # #             alphas[26+ord(s[left])-ord('A')] -= 1
        # #         if s[left].islower():
        # #             alphas[ord(s[left])-ord('a')] -= 1
        # #         left +=1
        # #     if equal(alphat, alphas):
        # #         if right-left < resultL-1:
        # #             result = s[left:right+1]
        # #             resultL = len(result)

        # #     right+=1
        # # return result
        # def getIndex(char):
        #     if char.islower():
        #         return ord(char) - ord('a')
        #     return 26 + ord(char) - ord('A')

        # def covers(alphat, alphas):
        #     for char in t:
        #         idx = getIndex(char)
        #         if alphas[idx] < alphat[idx]:
        #             return False
        #     return True

        # if len(t) == 0:
        #     return ""

        # alphat = [0] * 52
        # alphas = [0] * 52

        # for char in t:
        #     alphat[getIndex(char)] += 1

        # left = 0
        # result = ""
        # resultL = float("inf")

        # for right in range(len(s)):
        #     alphas[getIndex(s[right])] += 1

        #     while covers(alphat, alphas):
        #         if right - left + 1 < resultL:
        #             result = s[left:right + 1]
        #             resultL = right - left + 1

        #         alphas[getIndex(s[left])] -= 1
        #         left += 1

        # return result


        if not t:
            return ""

        need = Counter(t)
        window = defaultdict(int)

        have = 0
        need_count = len(need)

        left = 0
        res = [-1, -1]
        res_len = float("inf")

        for right in range(len(s)):
            char = s[right]
            window[char] += 1

            if char in need and window[char] == need[char]:
                have += 1

            while have == need_count:
                if right - left + 1 < res_len:
                    res = [left, right]
                    res_len = right - left + 1

                left_char = s[left]
                window[left_char] -= 1

                if left_char in need and window[left_char] < need[left_char]:
                    have -= 1

                left += 1

        l, r = res
        return "" if res_len == float("inf") else s[l:r + 1]