class Solution:
    def diffWaysToCompute(self, expression: str) -> List[int]:
        result = []

        if len(expression) == 0:
            return result

        if len(expression) == 1:
            return [int(expression)] 

        if len(expression) == 2 and expression[0].isdigit():
            return [int(expression)]

        for i, current_char in enumerate(expression):
            if current_char.isdigit():
                continue

            left_results = self.diffWaysToCompute(expression[:i])
            right_results = self.diffWaysToCompute(expression[i+1:])

            for left_value in left_results:
                for right_value in right_results:
                    if current_char == "+":
                        result.append(left_value+right_value)
                    elif current_char == "-":
                        result.append(left_value-right_value)
                    elif current_char == "*":
                        result.append(left_value*right_value)
        return result
                    


        