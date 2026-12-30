class MinStack:

    # push(0), push(1), pop(), top(), getMin()
    # stack = 0, 1 minStack = 1, 0

    def __init__(self):
        self.stack = []
        self.minStack = []

    def push(self, val: int) -> None:
        self.stack.append(val)
        if not self.minStack:
            self.minStack.append(val)
        else:
            curr_min = min(val, self.minStack[-1])
            self.minStack.append(curr_min)


    def pop(self) -> None:
        popped = self.stack.pop()
        self.minStack.pop()

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.minStack[-1]