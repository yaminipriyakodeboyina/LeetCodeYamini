class Solution:
    def minWindow(self, s: str, t: str) -> str:

        '''
        s t
        aabc
        zzzzazazcczbzzabacz
        azazczb
        abca
        return abca

        s zzabzzaz
        t ""
        return ""

        s ""
        t abd
        return ""

        s abc
        t kjh
        return ""
        dict calc t's char -> num
        windows char -> num
        head follow pointer
        iterate through the  head pointer through the string
                once we get the succes constraint window 
                decreament the follow pointer till we break the ciontraint and record minimum as go
                if constraint is broken then move head poiner to make the constraint true
                end if head pointer ran out len(s)
        Tc O(n)
        sc O(n) n = no of chars in s

        no of char reached the constraing
        b - 2

        '''
        if len(s) < len(t):
            return ""

        if len(s) >= 0 and t == "":
            return ""
        

        
        t_dict = defaultdict(int)
        
        for i, char in enumerate(t):
            t_dict[char]+=1

        window_dict = defaultdict(int)
        
        head = 0
        follow = 0
        have = 0 
        result = float("inf")
        result_follow = 0

        while head < len(s):
            if s[head] not in t_dict:
                head+=1
                continue
            window_dict[s[head]] += 1
            if window_dict[s[head]] == t_dict[s[head]]:
                have += 1

            
            while have == len(t_dict):
                if result > head-follow+1:
                    result = head-follow+1
                    result_follow = follow
                if s[follow] in t_dict:
                    window_dict[s[follow]] -= 1
                    if window_dict[s[follow]] < t_dict[s[follow]]:
                        have -=1
                follow += 1

            head += 1

        return s[result_follow:result_follow+result] if result != float("inf") else ""


        '''
        aba - t
        zabzaba - s
        t_dic  -> len(t_dict)-> 2
        a -> 2
        b -> 1
        len(s) - ->  7
        head    s[head]     follow       have        result      window_dict     
        0         z             0           0           0               {}
        1         a             0                                       a->1 
        2         b             0           1                           b->1          
        3         z             
        4         a             0           2           5  
        4         a             1           2           5
        4         a             2           1           4
        5         b             2           1           4
        6         a             2           2           4  
                                3           2           
                                4           1           3
        7

    result -=3
        




        '''

            
                    



        