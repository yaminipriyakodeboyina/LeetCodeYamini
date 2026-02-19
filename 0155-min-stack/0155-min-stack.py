class MinStack:

    def __init__(self):
        self.stack = list()
        self.minStack = list()

        

    def push(self, val: int) -> None:
        if not self.minStack or self.minStack[-1] >= val:
            self.minStack.append(val)
        self.stack.append(val)
        

    def pop(self) -> None:
        if not self.stack:
            return None
        if  self.minStack and self.stack[-1] == self.minStack[-1]:
            self.minStack.pop()
        self.stack.pop()
        

    def top(self) -> int:
        if self.stack:
            return self.stack[-1]
        

    def getMin(self) -> int:
        if self.minStack:
            return self.minStack[-1]
        


# Your MinStack object will be instantiated and called as such:
# obj = MinStack()
# obj.push(val)
# obj.pop()
# param_3 = obj.top()
# param_4 = obj.getMin()