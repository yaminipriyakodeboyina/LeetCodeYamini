class Solution:
    def findAnagrams(self, s: str, p: str) -> List[int]:


        '''

        p in s

        iterate over the p:
            cal the list[26]

        aab
        abac
        0
        ab

        abcccba
        '''
        p_code = [0]*26
        p_len = len(p)
        result = []
        left = 0
        for char in p:
            p_code[ord(char) - ord('a')] += 1

        s_code = [0]*26

        for i in range(len(s)):

            s_code[ord(s[i])-ord('a')] += 1

            if i >= p_len-1:
                if s_code == p_code:
                    result.append(left)
                s_code[ord(s[left])-ord('a')] -= 1
                left += 1

        return result


















        # '''
        # sliding window
        # p_code
        # s_code
        # iterate over s:
        #     add s_code
        #     if i>= len(p):
        #         start = 
        #         if s_code == p_code:
        #             add to result
        #         remove start
            
        # '''
        # '''
        # abc

        # cbaeabc

        
        # kkabck
        # return [2]

        # iterate oivr the s

        # incease window right till len(p)
        # if word other than p was met icreament left to right
        # if the char is in p we need increse the right
        # if condition is met
        #     save the left poinyter


        # for i

        # TC O(n)
        # SC O(p) p no of elemnts in p


        # '''
        # n = len(s)
        # left = 0
        # needed = [0] * 26
        
        # for j in range(len(p)):
        #     needed[ord(p[j]) - ord('a')] += 1

        # window = [0]*26
        # result = []
        
        # for i in range(n):    
        #     window[ord(s[i]) - ord('a')] += 1
        #     if i >= len(p)-1:
        #         if window == needed:
        #             result.append(left)
        #         window[ord(s[left]) - ord('a')] -= 1
        #         left += 1
        # return result
            


            

            

                








        




        # # '''
        # # string fo all alphabets
        # # create for p
        # # iterate over s and create alphs till p legth and move windiow
        # # if match savbe the start value
        # # '''
        # # plist = [0]*26 # cbaebabacd
        # # for char in p:
        # #     plist[ord(char)-ord('a')] += 1 # 1,1,1

        # # slist =  [0]*26
        # # result = []
        # # for i in range(len(s)):
        # #     slist[ord(s[i]) - ord('a')] += 1
        # #     if i >= len(p)-1:
        # #         start = i-len(p)+1
        # #         if slist == plist:
        # #             result.append(start)
                
        # #         slist[ord(s[start])-ord('a')] -= 1
        # # return result







        # # # '''
        # # # window = {}
        # # # for i in range(len(p)):
        # # #     window[p[i]] =window.get(p[i],0)+1
        
        # # # test= window.copy()
        # # # right = 0
        # # # left = 0

        # # # while right < len(s):

        # # #     for i in range(right, len(p)):
                
        # # #         test[s[right]] = test[s[right],0]-1
        # # #         if test[s[right]] < -1:
        # # #             right+=1
        # # #             left = right
        # # #             test = window.copy()

        # # #     if s[right] not in p:
        # # #         right+=1
        # # #         left = right
        # # #         test = window.copy()
        # # #     else:
        # # #         test[s[right]] = test[s[right],0]-1
        # # #         if test[s[right]] < -1:
        # # #             right+=1
        # # #             left = right
        # # #             test = window.copy()








        # # # '''
        
        # # # # anagram = Counter(p)
        # # # # result = []
        # # # # right =0
        # # # # left = 0
        # # # # window = dict()
        # # # # while right < len(s):
        # # # #     if s[right] in p:
        # # # #         window[s[right]] = window.get(s[right],0)+1
        # # # #         while window[s[right]] > anagram[s[right]]:
        # # # #             window[s[left]] -= 1
        # # # #             left+=1
                
        # # # #         if window == anagram:
        # # # #             result.append(left)
        # # # #         right+=1
        # # # #     else:
        # # # #         window = dict()
        # # # #         right+=1
        # # # #         left = right
        # # # # return result
                        

                 
        
        
        
        
        
        
        
        
        
        
        # # # # set to store slinding window
        # # # # Interate the first pointer
        # # # # if the window size is not valid
        # # # # increament the following pointer to make it validate
        # # # # add to out put whenever we have a valide anagram
 
        # # # # anagram = Counter(p)
        # # # # window = dict() 

        # # # # follow  = 0
        # # # # lead = 0
        # # # # result = []
        # # # # while lead < len(s): # 0 O(s)
        # # # #     if s[lead] in p: # c True
        # # # #         window[s[lead]] = window.get(s[lead],0) + 1 # 
                
        # # # #         while window[s[lead]] > anagram[s[lead]]: #O(p)
        # # # #                 window[s[follow]] -= 1
        # # # #                 follow +=1

        # # # #         if window == anagram:
        # # # #             result.append(follow)
        # # # #         lead +=1 
        # # # #     else:
        # # # #         window = dict()
        # # # #         lead += 1
        # # # #         follow = lead
        # # # # return result

        # # # # anagram = [0]* 26
        # # # # window = [0] * 26
        # # # # result =[]
        # # # # ns, np = len(s), len(p)
        # # # # for char in p: 
        # # # #     anagram[ord(char)- ord('a')] += 1 #111

        # # # # for i in range(ns): 
        # # # #     window[(ord(s[i]) - ord('a'))] += 1 # 12101

        # # # #     if i >= np: # 4>=3
        # # # #         window[ord(s[i-np])- ord('a')] -= 1 #11001

        # # # #     if window == anagram:
        # # # #         result.append(i-np+1) # 0
        # # # # return result




     
                    
                    
                    
                    
 
                
            

        
        