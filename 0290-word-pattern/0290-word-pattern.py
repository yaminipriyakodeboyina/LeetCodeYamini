class Solution:
    def wordPattern(self, pattern: str, s: str) -> bool:
        '''
        pattern abbc -> word apple apple bat cat
        a 
        p_to_s = {apple->a}
        s_to_p = {a-> apple}

        if len of pattern and length of s are not same return False
        slit s by space
        iterate over the lenth of s:
            if pattern[i] not in p_to_s and s[i] not in s_to_p
                s_to_p[s[i]] = p[i]
                p_to_s[p[i]] = s[i]
            
            elif s_to_p.get(s[i],"")==p[i] and p_tos.get(p[i],"")==s[i]
                    return False
        return True
                      length    ans
        p = a           1
        s = cat boat    2   return False

        p = abca
        s = apple cat boat apple
        s_word = apple, cat, boat, apple
        3 == 3

        i       s_words       p       p_to_s        s_to_p      
        0       apple         a        a-> apple    apple->a
        1        cat          b        b->cat       cat-> b
        2       boat          c        c-> boat     boat->c
        3       apple         a
        True

        p = abca
        s = apple cat boat cat
        s_word = apple, cat, boat, cat
        3 == 3

        i       s_words       p       p_to_s        s_to_p      
        0       apple         a        a-> apple    apple->a
        1        cat          b        b->cat       cat-> b
        2       boat          c        c-> boat     boat->c
        3       cat           a
    
        apple != cat or b != a
        return False
        '''


        p = pattern
        s_words =  s.split(" ")
        if len(p) != len(s_words):
            return False

        p_to_s = defaultdict(str)
        s_to_p = defaultdict(str)
        for i in range(len(p)):
            if p[i] not in p_to_s and s_words[i] not in s_to_p:
                p_to_s[p[i]] = s_words[i]
                s_to_p[s_words[i]] = p[i]
            else:
                if p_to_s[p[i]] != s_words[i] or s_to_p[s_words[i]] != p[i]:
                    return False
        return True

        