class Solution:
    def minWindow(self, s: str, t: str) -> str:

        '''
        s = "" t = ""
        left and right

        We left, right = 0,0
        iterate right to have the alll the letter is in t
        we decremet left and update the min length and break the constarint
        continue increment right till we get constraint right
        till we reach right to end
        return min '''


        need = Counter(t)
        window = defaultdict(int)

        left = 0
        result = [-1,-1]
        n = len(s)
        have = 0
        min_length = float("inf")
        for right in range(n):
            window[s[right]] += 1

            if s[right] in need and need[s[right]] == window[s[right]]:
                have += 1

            while have == len(need):
                if min_length > right-left+1:
                    min_length = right-left+1
                    result = [left, right]
                window[s[left]] -= 1
                if s[left] in need and window[s[left]] < need[s[left]]:
                    have -= 1
                left += 1
        l, r = result
        return s[l:r+1] if min_length != float("inf") else ""

        
        # need = Counter(t)
        # window = defaultdict(int)
        # left  = 0
        # result = [-1,-1]
        # min_length = float("inf")
        # n = len(s)
        # have = 0
        # for right in range(n):
        #     window[s[right]] += 1

        #     if s[right] in need and window[s[right]] == need[s[right]]:
        #         have += 1
            
        #     while have == len(need):
        #         if min_length > right-left+1:
        #             min_length = right-left+1
        #             result = [left, right]
        #         window[s[left]] -= 1
        #         if s[left] in need and window[s[left]] < need[s[left]]:
        #             have -= 1
        #         left += 1
        # l,r = result
        # return s[l:r+1] if min_length != float("inf") else ""


        




        # counter = Counter(s)
        # charSofar_dict = defaultdict(int)
        # left, right = 0,0
        # result = [-1,-1]
        # min_length = float("inf")
        # n = len(s)
        # for right in range(n):
        #     if s[i] in counter:
        #         charSofar_dict[s[i]] += 1

        #     if len(counter.keys()) == len(charSofar_dict.keys()):
        #             if i-left+1 < min_length:
        #                 min_length = i-left+1
        #                 result = [left, i]
        #                 charSofar_dict[s[left]] -= 1
        #                 left += 1
                        
        #     while s[left] not in charSofar_dict:
        #         left += 1
            

            

            





        # '''
        # SLIDING WINDOW
        # list of 26 alpohs
        # def compare(alphat,alphas):
        #     for char in t:
        #         if char.islower() and alphat[ord[char]-ord['a']] >  alphas[ord[char]-ord['a']]
        #             return true
        #         if char.isupper() and alphat[26+ord[char]-ord['A']] >  alphas[26+ord[char]-ord['A']]
        #             return true
        #     return false

        # def equal(alphat,alphas):
        #     for char in t:
        #         if char.islower() and alphat[ord[char]-ord['a']] !=  alphas[ord[char]-ord['a']]
        #             return false
        #         if char.isupper() and alphat[26+ord[char]-ord['A']] !=  alphas[26+ord[char]-ord['A']]
        #             return false
        #     return true
                




        # alphat = [0]*52
        # alphas = [0]*52
        # for char in t:
        #     if char.islower():
        #         alphat[ord[char]-ord['a']] += 1
        #     if char.isupper():
        #         alphat[26+ord[char]-ord['A']] += 1
        
        # left = 0
        # right =0
        # result = None

        # while right < len(s):
        #     char = s[right]
        #     if s[right].isupper():
        #         alphas[26+ord[s[right]]-ord['A']] += 1
        #     if s[right].islower():
        #         alphas[ord[s[right]]-ord['a']] += 1
        #     while compare(alphat, alphas):
        #         if s[left].isupper():
        #             alphas[26+ord[s[left]]-ord['A']] -= 1
        #         if s[left].islower():
        #             alphas[ord[s[left]]-ord['a']] -= 1
        #     if equal(alphat, alphas):
        #         if right-left < len(result)-1:
        #             result = s[left:right+1]

        #     right+=1
        # return result




        # '''
        

        # # def needsDecrement(alphat,alphas):
        # #     for char in t:
        # #         if char.islower() and alphas[ord(char)-ord('a')] >  alphat[ord(char)-ord('a')]:
        # #             return True
        # #         if char.isupper() and alphas[26+ord(char)-ord('A')] >  alphat[26+ord(char)-ord('A')]:
        # #             return True
        # #     return False

        # # def equal(alphat,alphas):
        # #     for char in t:
        # #         if char.islower() and alphat[ord(char)-ord('a')] <  alphas[ord(char)-ord('a')]:
        # #             return False
        # #         if char.isupper() and alphat[26+ord(char)-ord('A')] <  alphas[26+ord(char)-ord('A')]:
        # #             return False
        # #     return True
                
        # # if len(t) == 0:
        # # #     return None
        # # # alphat = [0]*52
        # # # alphas = [0]*52
        # # # for char in t:
        # # #     if char.islower():
        # # #         alphat[ord(char)-ord('a')] += 1
        # # #     if char.isupper():
        # # #         alphat[ord(char)-ord('A')+26] += 1
        
        # # # left = 0
        # # # right =0
        # # # result = ""
        # # # resultL = float("inf")

        # # # while right < len(s):
        # # #     if s[right].isupper():
        # # #         alphas[26+ord(s[right])-ord('A')] += 1
        # # #     if s[right].islower():
        # # #         alphas[ord(s[right])-ord('a')] += 1
        # # #     while needsDecrement(alphat, alphas) or (left< right and s[left] not in t):
        # # #         if s[left].isupper():
        # # #             alphas[26+ord(s[left])-ord('A')] -= 1
        # # #         if s[left].islower():
        # # #             alphas[ord(s[left])-ord('a')] -= 1
        # # #         left +=1
        # # #     if equal(alphat, alphas):
        # # #         if right-left < resultL-1:
        # # #             result = s[left:right+1]
        # # #             resultL = len(result)

        # # #     right+=1
        # # # return result
        # # def getIndex(char):
        # #     if char.islower():
        # #         return ord(char) - ord('a')
        # #     return 26 + ord(char) - ord('A')

        # # def covers(alphat, alphas):
        # #     for char in t:
        # #         idx = getIndex(char)
        # #         if alphas[idx] < alphat[idx]:
        # #             return False
        # #     return True

        # # if len(t) == 0:
        # #     return ""

        # # alphat = [0] * 52
        # # alphas = [0] * 52

        # # for char in t:
        # #     alphat[getIndex(char)] += 1

        # # left = 0
        # # result = ""
        # # resultL = float("inf")

        # # for right in range(len(s)):
        # #     alphas[getIndex(s[right])] += 1

        # #     while covers(alphat, alphas):
        # #         if right - left + 1 < resultL:
        # #             result = s[left:right + 1]
        # #             resultL = right - left + 1

        # #         alphas[getIndex(s[left])] -= 1
        # #         left += 1

        # # return result


        # if not t:
        #     return ""

        # need = Counter(t)
        # window = defaultdict(int)

        # have = 0
        # need_count = len(need)

        # left = 0
        # res = [-1, -1]
        # res_len = float("inf")

        # for right in range(len(s)):
        #     char = s[right]
        #     window[char] += 1

        #     if char in need and window[char] == need[char]:
        #         have += 1

        #     while have == need_count:
        #         if right - left + 1 < res_len:
        #             res = [left, right]
        #             res_len = right - left + 1

        #         left_char = s[left]
        #         window[left_char] -= 1

        #         if left_char in need and window[left_char] < need[left_char]:
        #             have -= 1

        #         left += 1

        # l, r = res
        # return "" if res_len == float("inf") else s[l:r + 1]