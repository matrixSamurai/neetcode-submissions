class MinStack:

    def __init__(self):
        self.stack = []
        self.currMin = None
        
    def push(self, val: int) -> None:

        self.currMin = min(self.currMin, val) if self.currMin is not None else val
        print(self.currMin)
        self.stack.append((val, self.currMin))
        

    def pop(self) -> None:

        self.stack.pop()
        if self.stack:
            self.currMin = self.stack[-1][1]
        else:
            self.currMin = None
        

    def top(self) -> int:

        return self.stack[-1][0]
        

    def getMin(self) -> int:

        return self.stack[-1][1]
        
