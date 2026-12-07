class MinStack:

    def __init__(self):
        self.stack = []
        self.minstack = []

    def push(self, val: int) -> None:
        self.stack.append(val)

        # check whether minimum stack is non empty
        if self.minstack:

            # compare the new value with the prev min
            # self.minstack[-1] retrieves prev min
            # store the smaller value as new min
            # time: O(1)
            minimum = min(val, self.minstack[-1])
        else:
            # if minstack is empty, let the first value be the minimum
            # O(1) time
            minimum = val

        # push the calculated minimum onto the minimum stack
        # This keeps track of the minimum value at each stack position
        # Time: O(1) amortised
        # Space: O(1) additional storage per push
        self.minstack.append(minimum)

    def pop(self) -> None:
        self.stack.pop()
        self.minstack.pop()

    def top(self) -> int:
        return self.stack[-1]


    def getMin(self) -> int:
        return self.minstack[-1]
        
