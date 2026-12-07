class Solution:
    def isValid(self, s: str) -> bool:
        
        dictparenthese = {}
        dictparenthese[")"] = "("
        dictparenthese["]"] = "["
        dictparenthese["}"] = "{"

        stack = []

        for letter in s:
            if letter in ("(", "[", "{"):
                stack.append(letter)
            elif letter in dictparenthese:
                if len(stack) == 0:
                    return False
                poppedElement = stack.pop()
                if dictparenthese[letter] != poppedElement:
                    return False

        return len(stack) == 0

        