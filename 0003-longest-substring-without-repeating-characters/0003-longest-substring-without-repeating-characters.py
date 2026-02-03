class Solution:   
    def lengthOfLongestSubstring(self, s: str) -> int:   
        
        i,j = 0, 0
        window = set()

        l =0
        while(j<len(s)):
            if s[j] not in window:
                window.add(s[j])
                l = max(l, j-i+1)
                j +=1
            else:
                while (s[i] != s[j]):
                    window.remove(s[i])
                    i=i+1
                    
                j+=1
                i+=1
        return l



            

            
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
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
        
                
                
        