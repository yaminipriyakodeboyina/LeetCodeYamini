class Solution:
    def findAnagrams(self, s: str, p: str) -> List[int]:

        # set to store slinding window
        # Interate the first pointer
        # if the window size is not valid
        # increament the following pointer to make it validate
        # add to out put whenever we have a valide anagram
        def validate_anagram(window):
            for k in anagram:
                if window.get(k,0) != anagram[k]:
                    return False
            return True
                
        anagram = dict() # a-1, b-1, c-1
        for char in p:
            anagram[char] = anagram.get(char, 0) + 1
        window = dict() # c-1

        follow  = 0
        lead = 0
        result = []
        while lead < len(s): # 0
            if s[lead] in p: # c True
                window[s[lead]] = window.get(s[lead],0) + 1 # 
                
                while window[s[lead]] > anagram[s[lead]]:
                        window[s[follow]] -= 1
                        follow +=1

                if validate_anagram(window):
                    result.append(follow)
                lead +=1 
            else:
                window = dict()
                lead += 1
                follow = lead
        return result




                
                    
                    
                    
                    
 
                
            

        
        