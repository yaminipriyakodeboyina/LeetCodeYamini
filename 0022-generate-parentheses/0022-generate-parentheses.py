class Solution:
    def generateParenthesis(self, n: int) -> List[str]:

        result = []
        path = []

        def generate(left, right):
            if left == n and right == n:
                result.append("".join(path))
                return 
            
            if left < n:
                path.append('(')
                generate(left+1, right)
                path.pop()

            if right < left:
                path.append(')')
                generate(left, right+1)
                path.pop()
        
        generate(0,0)
        return result


















        # ans=[]
        # def build(s=[],left=0,right=0):
        #     if left==n and right==n:
        #         ans.append("".join(s))
        #         # return
        #     else:
        #         if left <n:
        #             s.append('(')
        #             build(s,left+1,right)
        #             s.pop()
        #         if right<left:
        #             s.append(')')
        #             build(s,left,right+1)
        #             s.pop()
        # build()
        # return ans
        # # ans = []
        # # def backtrack(S = [], left = 0, right = 0):
        # #     if len(S) == 2 * n:
        # #         ans.append("".join(S))
        # #         return
        # #     if left < n:
        # #         S.append("(")
        # #         backtrack(S, left+1, right)
        # #         S.pop()
        # #     if right < left:
        # #         S.append(")")
        # #         backtrack(S, left, right+1)
        # #         S.pop()
        # # backtrack()
        # # return ans
        