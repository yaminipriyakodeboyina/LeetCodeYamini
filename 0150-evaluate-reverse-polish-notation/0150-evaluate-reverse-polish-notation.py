class Solution:
    def evalRPN(self, tokens: List[str]) -> int:


        '''
        stack

        result

        iterate over the elements:
        if isnum():
            add to the stack
        else:
            pop
            pop
            cal
            add back to teh stack

        return stack[-1] if len(stack) == 0 else -1
        '''

        def operation(num1, num2, operation):

            if operation == "+":
                return num1+num2
            elif operation == "-":
                return num1-num2
            elif operation == "*":
                return num1*num2
            else:
                return int(num1/num2)

        stack = []
        for char in tokens:
            if char not in {"+", "-", "*", "/"}:
                stack.append(int(char))
            else:
                if len(stack) < 2:
                    return -1
                num2 = stack.pop()

                num1 = stack.pop()
                stack.append(operation(num1, num2, char))
        return stack[-1]

        