class Solution:   
    def lengthOfLongestSubstring(self, s: str) -> int: 

        '''
        window = {}

        iterate over the s:
            if s[i] in dict
                while left >i:
                    del window[key]

            add to the dict char - i
            cal length
        return longest
        '''

        if not s:
            return 0

        window = {}
        left = 0 
        result = float("-inf")
        for i, char in enumerate(s):

            if char in window:
                index = window[char]
                while left <= index:
                    del window[s[left]]
                    left += 1
            
            window[char] = i
            result = max(result, i-left+1)
        return result

        # if not s:
        #     return 0

        # window = {}
        # left = 0 
        # result = float("-inf")
        # for i, char in enumerate(s):

        #     if char in window and window[char] >= left:
        #         left = window[char]+1
                
        #     window[char] = i
        #     result = max(result, i-left+1)
        # return result




        








        # '''
        # longest

        # iterate over the chars and increase the window
        # if the duplicate jelemnet exist 
        # Shrink till the window is valid
        # return the longest
        # TC = O(n)
        # SC : O(n)
        # '''

        # window = dict()

        # left = 0
        # result = 0
        # for right in range(len(s)):
        #     if s[right] in window:
        #         shrink_index = window[s[right]]
        #         while left <= shrink_index:
        #             del window[s[left]]
        #             left += 1
        #     window[s[right]] = right
        #     result = max(result, right-left+1)
        # return result

                    


        # # '''
        # # without duplicate char
        # # if len(s) == 0:
        # #     return 0
        # # left = 0
        # # iterate throught the s
        # #     if s[i] in window and window[s[i]] >=left:
        # #         left = window[s[i]]+1
        # #     window[s[i]] = i
        # #     result = max(result, i-left+1)
        # # return result


        # # Clue/pattern: maximum sliding window
        # # Brute-force bottleneck: cal window from each index O(n^2)
        # # State/data structure: hashmap and sliding window
        # # Invariant: window should not contai=n duplicate elemenyts
        # # Main transition:     if s[i] in window and window[s[i]] >=left:  left = window[s[i]]+1
        # # What changed from the hard problem: hard is minimum , this maximum so increase the window to make invalid, shrink to valid
        # # BREAK test with expected answer: 
        # # Complexity:tc O(n)  sc O(n)
        # # '''

        # # if len(s) == 0:
        # #     return 0
        # # left = 0
        # # window = {}
        # # result = 0
        # # for i, char in enumerate(s):
        # #     if char in window and window[char] >= left:
        # #         left = window[char]+1
        # #     window[char] = i
        # #     result = max(result, i-left+1)
        # # return result
        # # # '''
        # # # window = {}
        # # # char - index
        # # # iterate on s:
        # # #     if char in window:
        # # #         iterat over i to window[char]:
        # # #             remove chars fromw window
        # # #     add char to window
        # # #     max_length = max(max_legnth, j-i+1)
        # # # return max_length
        # # # '''











        # # # '''
        # # # window = {}

        # # # first = 0
        # # # second = 0
        # # # result = 0
        # # # while first < len(s):
        # # #     if s[first] in window:
        # # #         while s[first] in window:
        # # #             window.remove(s[second])
        # # #             second+=1

        # # #     window.add(s[first])
        # # #     first += 1
        # # #     result = max(result, len(window))
        # # # return result
        # # # TC : O(n)
        # # # SC: O(n)
        # # # ''' 

        # # # if len(s) == 0:
        # # #     return 0

        # # # window = set()

        # # # first = 0
        # # # second = 0
        # # # result = 0
        # # # while first < len(s):
        # # #     if s[first] in window:
        # # #         while s[first] in window:
        # # #             window.remove(s[second])
        # # #             second+=1

        # # #     window.add(s[first])
        # # #     first += 1
        # # #     result = max(result, len(window))
        # # # return result

        # # # # # Brute O(n^2)
        # # # # # O(n) with sliding window
        # # # # #iterate from start
        # # # # # 2 pointers and set to track the duplicates
        # # # # # increase the lead pointer, and decrease the following pointer if faced duplicates
        # # # # # calculate the length and save max

        # # # # if s is None: # s = "abcabcbb"
        # # # #     return 0 
        # # # # window = {} # ()
        # # # # lead = follow = 0
        # # # # result = 0
        # # # # while lead < len(s): # 3 < 4
        # # # #     if s[lead] in window: #   True
        # # # #         follow = max(window[s[lead]]+1, follow) #2
                
        # # # #     window[s[lead]] = lead #{a-0, b-2}
        # # # #     result = max(result, lead-follow+1) # 2
        # # # #     lead += 1 # 3
        # # # # return result
                
                

        

















        
        # # # # # i,j = 0, 0
        # # # # # window = {}

        # # # # # l =0
        # # # # # while(j<len(s)):
        # # # # #     if s[j]  in window:
        # # # # #         i = max(i, window[s[j]])
        # # # # #     l = max(l, j-i+1)
        # # # # #     window[s[j]] = j+1 
        # # # # #     j+=1
        # # # # # return l



            

            
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        # # # # k={}
        # # # # largest=i=count=0
        # # # # while i<len(s):
        # # # #     if s[i] in k:
        # # # #         # if largest < count:
        # # # #         #     largest=count
        # # # #         largest=max(largest,count)
        # # # #         i=k[s[i]]
        # # # #         if largest >= len(s)-i:
        # # # #             break
        # # # #         k={}
        # # # #         count=0
        # # # #     else:
        # # # #         k[s[i]]=i
        # # # #         count= count+1
        # # # #     i=i+1
        # # # # return max(largest,count)
        
        # # # # k={}
        # # # # res=0
        # # # # left=right=0
        # # # # while right < len(s):
        # # # #     if s[right] in k and k[s[right]]>=left and k[s[right]]<right:
        # # # #         left=k[s[right]]+1
        # # # #     res=max(right-left+1,res)
        # # # #     k[s[right]]=right
        # # # #     right= right+1
        # # # # return res
        # # # # ans = 0
        # # # # dic = {}
        # # # # st = ''
        # # # # for i in range(len(s)):
        # # # #     if s[i] not in st:
        # # # #         st += s[i]
        # # # #         dic[s[i]] = i
        # # # #     else:
        # # # #         ans = max(len(st), ans)
        # # # #         j = dic[s[i]]
        # # # #         st = s[j+1:i+1]
        # # # #         dic[s[i]] = i
        # # # # ans = max(len(st), ans)
        # # # # return ans
        
                
                
        