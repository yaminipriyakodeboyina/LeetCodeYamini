class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        '''
        stack
        iterate through each char
        append the numbers
        wif expressions , pop two elents and do operation and then add to stack
        return whats left in the stack 
        use //
        '''
        def calculate(num1, num2, char):
            if char == '+':
                return num1+num2
            elif char == '-':
                return num1-num2
            elif char == '*':
                return num1*num2
            else:
                return int(num1/num2)
        stack = [] # 9
        for char in tokens: # ["2","1","+","3","*"]
            if char in "+-*/":  # 
                num2 = stack.pop() # 1
                num1 = stack.pop() # 2
                result = calculate(num1, num2, char) # 3
                stack.append(result)
            else:
                stack.append(int(char)) # 
        return stack[0]

        # 22