class Solution:
    def makeGood(self, s: str) -> str:
        '''

          
        leEt


        ''' 
        write = 0
        s = list(s)
        for read in range(len(s)):

            if write > 0 and s[write-1].swapcase() == s[read]:
                write -= 1
            else:
                s[write] = s[read]
                write += 1
        return "".join(s[:write])

        # stack = []

        # for char in s:
        #     if stack and stack[-1].swapcase() == char:
        #         stack.pop()
        #     else:
        #         stack.append(char)
        # return "".join(stack)

        # stack = []

        # for char in s:

        #     if stack and stack[-1].swapcase() == char:
        #         stack.pop()
        #     else:
        #         stack.append(char)
        # return "".join(stack)
        
        # stack =[]
        
        # for c in s:
        #     if stack and c == stack[-1].swapcase():
        #             stack.pop()
        #     else:
        #         stack.append(c)
        # return "".join(stack)

        # # end=0
        # # for curr in range(0, len(s)):
        # #     if end > 0 and s[end-1] == s[curr].swapcase():
        # #         end = end -1
        # #     else:
        # #         s[end] = s[curr]
        # #         end = end +1




                    
        
        