class Solution:
    def generateParenthesis(self, n: int) -> List[str]:

        '''
        n = 2
        {}{}
        {{}}

        bactracking

        open == closed {
        open < closed {,}
        open = 0 }

        1,1
        { - 0,1
        {} 0,0
        time complexity 2 ^n
        space n*2^n
        '''

        def dp(open_, close):
            if open_ == 0 and close == 0:
                result.append("".join(path[::]))
                return
            
            if open_ > 0:
                path.append("(")
                dp(open_-1, close)
                path.pop()
            if open_ < close:
                path.append(")")
                dp(open_, close-1)
                path.pop()
                


        path = []
        result = []
        dp(n, n)
        return result

        