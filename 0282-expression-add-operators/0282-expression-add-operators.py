class Solution:
    def addOperators(self, num: str, target: int) -> List[str]:
        


        def backtracking(index, prev_operand, current_operand, value):

            if index == n:
                if value == target and current_operand == 0:
                    result.append("".join(path[1:]))
                return 

            current_operand = (current_operand*10) + int(num[index])
            cur_operand_str = str(current_operand)

            if current_operand > 0:
                backtracking(index+1, prev_operand, current_operand, value)            

            #addition
            path.append("+")
            path.append(cur_operand_str)
            backtracking(index+1, current_operand, 0, value+current_operand)
            path.pop()
            path.pop()

            if path:
                path.append("-")
                path.append(cur_operand_str)
                backtracking(index+1, -current_operand, 0, value-current_operand)
                path.pop()
                path.pop()

                path.append("*")
                path.append(cur_operand_str)
                backtracking(index+1, prev_operand*current_operand ,0, value - prev_operand + (prev_operand*current_operand))
                path.pop()
                path.pop()


        n = len(num)
        result = []
        path = []
        backtracking(0,0,0,0)
        return result