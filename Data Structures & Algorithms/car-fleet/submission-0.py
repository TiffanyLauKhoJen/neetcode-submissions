class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        
        stack = []
        carpairs = list(zip(position, speed))
        carpairs.sort(reverse=True)
        for position, speed in carpairs:
            time = (target - position)/speed
            if len(stack) == 0:
                stack.append(time)
            if time <= stack[-1]:
                continue 
            elif time > stack[-1]:
                stack.append(time)

        return(len(stack))
