class Solution:
    def evalRPN(self, tokens: list[str]) -> int:
        stack = []

        # iterate though each token in input list, time: O(N)
        for s in tokens:

            # check whether token is an arithmetic operator
            # time: O(1) because only 4 operators
            if s in ("+", "-", "*", "/"):

                # ensure there are at least 2 operands for calculation, time: O(1)
                if len(stack) >= 2:

                    # pop two most recent operands, time O(1) amortised
                    first = stack.pop()
                    second = stack.pop()

                    # Perform the corresponding arithmetic operation
                    # Time: O(1) assuming fixed-size integers
                    if s == "+":
                        result = second + first
                    elif s == "-":
                        result = second - first
                    elif s == "*":
                        result = second * first
                    else:
                        # Convert to integer to truncate towards zero
                        result = int(second / first)

                # Push the calculated result back onto the stack
                # Time: O(1) amortised
                stack.append(result)
            else:
                # If the token is an operand, convert it from
                # a string to an integer and push it onto the stack
                # Time: O(1) for bounded-length integers
                stack.append(int(s))
        # The remaining element represents the final result
        # Time: O(1)
        return stack[-1]


        # Time Complexity: O(n)
        # - Traverse all n tokens once.
        # - Each token requires a constant number of stack or arithmetic operations.
        # Space Complexity: O(n)
        # - The stack may store a number of operands proportional to n in the worst case.
        # - Temporary variables require O(1) space.