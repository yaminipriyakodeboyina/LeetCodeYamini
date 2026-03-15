class Solution:   
    def lengthOfLongestSubstring(self, s: str) -> int: 

        # Brute O(n^2)
        # O(n) with sliding window
        #iterate from start
        # 2 pointers and set to track the duplicates
        # increase the lead pointer, and decrease the following pointer if faced duplicates
        # calculate the length and save max

        if s is None: # s = "abcabcbb"
            return 0 
        window = {} # ()
        lead = follow = 0
        result = 0
        while lead < len(s): # 2 < 4
            if s[lead] in window: #   True
                follow = max(window[s[lead]]+1, follow) #2
                
            window[s[lead]] = lead #{a-0, b-2}
            result = max(result, lead-follow+1) # 2
            lead += 1 # 3
        return result
                
                

        

















        
        # i,j = 0, 0
        # window = {}

        # l =0
        # while(j<len(s)):
        #     if s[j]  in window:
        #         i = max(i, window[s[j]])
        #     l = max(l, j-i+1)
        #     window[s[j]] = j+1 
        #     j+=1
        # return l



            

            
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        # k={}
        # largest=i=count=0
        # while i<len(s):
        #     if s[i] in k:
        #         # if largest < count:
        #         #     largest=count
        #         largest=max(largest,count)
        #         i=k[s[i]]
        #         if largest >= len(s)-i:
        #             break
        #         k={}
        #         count=0
        #     else:
        #         k[s[i]]=i
        #         count= count+1
        #     i=i+1
        # return max(largest,count)
        
        # k={}
        # res=0
        # left=right=0
        # while right < len(s):
        #     if s[right] in k and k[s[right]]>=left and k[s[right]]<right:
        #         left=k[s[right]]+1
        #     res=max(right-left+1,res)
        #     k[s[right]]=right
        #     right= right+1
        # return res
        # ans = 0
        # dic = {}
        # st = ''
        # for i in range(len(s)):
        #     if s[i] not in st:
        #         st += s[i]
        #         dic[s[i]] = i
        #     else:
        #         ans = max(len(st), ans)
        #         j = dic[s[i]]
        #         st = s[j+1:i+1]
        #         dic[s[i]] = i
        # ans = max(len(st), ans)
        # return ans
        
                
                
        