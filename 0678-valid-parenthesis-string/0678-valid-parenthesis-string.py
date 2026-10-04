class Solution:
    def checkValidString(self, s: str) -> bool:



    #     '''

    #     ()
    #     (*)

    #     (*

    #     *)

        

    #     *
    #     '''








    #     # '''
    #     # two stacks
    #     # ( push
    #     # ) pop
    #     # * push in another stack
    #     # index in stack



    #     # ()

    #     # # '''
    #     # # open_brackets = []
    #     # # asterisks = []
    #     # # for i in range(len(s)):
    #     # #     if s[i] == "(":
    #     # #         open_brackets.append(i)
    #     # #     elif s[i] == "*":
    #     # #         asterisks.append(i)
    #     # #     elif s[i] == ")":
    #     # #         if open_brackets:
    #     # #             open_brackets.pop()
    #     # #         elif asterisks:
    #     # #             asterisks.pop()
    #     # #         else:
    #     # #             return False
                
        
    #     # # while open_brackets:
    #     # #     if not asterisks:
    #     # #         return False
    #     # #     if open_brackets.pop() > asterisks.pop():
    #     # #         return False
        
    #     # # return True

    #     # length = len(s)
    #     # open_count = 0
    #     # close_count = 0
    #     # for i in range(length):

    #     #     if s[i] == "(" or s[i] == "*":
    #     #         open_count += 1
    #     #     else:
    #     #         open_count -= 1

    #     #     if s[length-1-i] == ")" or s[length-1-i] == "*":
    #     #         close_count +=1
    #     #     else:
    #     #         close_count -= 1

    #     #     if open_count < 0 or close_count < 0:
    #     #         return False

    #     # return True


    # '''

    # ((*))
    # 2
    # '''

        n = len(s)

        open_count = 0
        closed_count = 0

        for i in range(len(s)):

            if s[i] in "(*":
                open_count += 1
            else:
                open_count -= 1
            
            if s[n-1-i] in ")*":
                closed_count += 1
            else:
                closed_count -= 1
            
            if open_count < 0 or closed_count < 0:
                return False
        return True

