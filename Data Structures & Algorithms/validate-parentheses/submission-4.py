class Solution:
    def isValid(self, s: str) -> bool:
        
        # initialise an empty stack
        # O(1) time
        # O(n) space as it can grow to store n characters
        stack = []

        # map closing brackets to opening brackets
        # O(1) time and O(1) space as there are always 3 entries
        closeToOpen = {")": "(", "]": "[", "}": "{"}

        # iterate through each character in the string
        # time: O(N)
        for c in s:

            # check whether c is closing bracket, O(1) time
            if c in closeToOpen:

                # check whether stack is non-empty and whether the top 
                # element matches the required opening bracket
                # time O(1)
                if stack and stack[-1] == closeToOpen[c]:

                    # remove matched opening bracket, O(1) amortized
                    stack.pop()
                else:

                    # if brackets do not match each other or if no 
                    # opening bracket to match, O(1) time
                    return False
            else:

                # push opening bracket onto the stack
                # time: O(1) amortised per insertion
                # space: O(N) across all insertions
                stack.append(c)

        # Return True only if all opening brackets have been matched
        # Time: O(1)
        return True if not stack else False

        # Overall Time Complexity: O(n)
        # Overall Space Complexity: O(n)
