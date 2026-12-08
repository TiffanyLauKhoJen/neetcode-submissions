class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        
        stack = []
        for s in tokens:
            if s in ("+", "-", "*", "/"):
                if len(stack) >= 2:
                    first = stack.pop()
                    second = stack.pop()
                    if s == "+":
                        result = second + first
                    elif s == "-":
                        result = second - first
                    elif s == "*":
                        result = second * first
                    else:
                        result = int(second / first)
                stack.append(result)
            else:
                stack.append(int(s))
        
        return stack[-1]