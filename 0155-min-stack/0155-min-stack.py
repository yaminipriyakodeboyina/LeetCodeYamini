class MinStack:

    def __init__(self):
        self.minStack = []
        self.monoMinStack = []

    def push(self, value: int) -> None:
        self.minStack.append(value)
        if not self.monoMinStack or self.minStack[self.monoMinStack[-1]] > value:
            self.monoMinStack.append(len(self.minStack)-1)    


    def pop(self) -> None:
        if len(self.minStack) - 1 == self.monoMinStack[-1]:
            self.monoMinStack.pop()
        self.minStack.pop()

    def top(self) -> int:
        return self.minStack[-1]

    def getMin(self) -> int:
        if self.monoMinStack:
            return self.minStack[self.monoMinStack[-1]]
        else:
            return None


# Your MinStack object will be instantiated and called as such:
# obj = MinStack()
# obj.push(value)
# obj.pop()
# param_3 = obj.top()
# param_4 = obj.getMin()
# time complexity O(1)
# space complexity O()