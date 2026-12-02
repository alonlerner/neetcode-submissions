class MinStack:

    def __init__(self):
        self.stack = []
        self.min_ind = []

    def push(self, val: int) -> None:
        self.stack.append(val)
        if not self.min_ind or val < self.stack[self.min_ind[-1]]:
            self.min_ind.append(len(self.stack) - 1)

    def pop(self) -> None:
        self.stack.pop()
        if len(self.stack) == self.min_ind[-1]:
            self.min_ind.pop()

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.stack[self.min_ind[-1]]
