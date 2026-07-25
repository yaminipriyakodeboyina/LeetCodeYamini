class Solution:
    def calculate(self, s: str) -> int:

        '''
        + = * /

        -1-(2+3)

        1 
        operators
        (
        operand operator
        stack

        ietrate over the string
            if its operaor save as operator,
            if operand cal with result save as operand
            if open push present operand and operator to stack
            contiinue cal operand
            if ) pop teh operator and operad and cal and save to operand
        T O(n). SC O(n)
        '''

        n = len(s)
        operator = "+"
        operand = 0
        stack = []

        def cal(num1, operator, num2):
            if operator == "+":
                return num1+num2
            else:
                return num1-num2
        i = 0
        while i < len(s):

            if s[i].isdigit():
                j = i
                num = 0
                while j < n and (s[j].isdigit() or s[j] == " "):
                    if s[j].isdigit():
                        num = num*10+int(s[j])
                    j+=1
                operand = cal(operand, operator, num)
                i = j
            elif s[i] in "+-":
                operator = s[i]
                i+=1
            elif s[i] == "(":
                stack.append(operand)
                stack.append(operator)
                operand = 0
                operator = "+"
                i+=1
            elif s[i] == ')':
                operator = stack.pop()
                num1 = stack.pop()
                operand = cal(num1, operator, operand)
                i+=1
            else:
                i+=1
        return operand

        '''
        1+(2-3)
        
    i    operand         operator            stack           
    0        0               +                       
    1        1               +       
    2(       0               +                   1+                     
    3        2               -
    5        -1
    6         0  

        '''
            

























        # '''
        # 1+(2-3)

        # 1 ( 2 - 3
        # 1-1
        # result =0
        # iterate through s

        # if char.isdigit()
        #     add to stack
        # elif open brace
        #     add to stack
        # elif "-"
        #     add to stack
        # elif ")":
            
        #     while stack[-1] == "(":
        #             char = stack.pop
        #             if char == "-":
        #                 result * -1
        #             else charisdigit:
        #                 result += int(char)
        #     stack.pop
        
        # if anything left in stack 
        # while stack not None
        #             char = stack.pop
        #             if char == "-":
        #                 result * -1
        #             else charisdigit:
        #                 result += int(char)
        #     stack.pop
        # return result
        # '''
        # stack = []
        # result = 0
        # i=0
        # while i < len(s):

        #     if s[i].isdigit():
        #         operand = 0
        #         while s[i].isdigit():
        #             operand = (operand*10) + int(s[i])
        #             i+=1
        #         stack.append(operand)
        #     elif s[i] == "-":
        #         stack[-1] = -1*stack[-1]
        #         i+=1
        #     elif s[i] == ")":
        #         while stack[-1] == "(":
        #             result += stack.pop()
        #         stack.pop()
        #         i+=1
        # return result

        