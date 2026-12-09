class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        
        stack = []                         
        output = [0] * len(temperatures)    
        for idx, temp in enumerate(temperatures):
            while stack and temp > stack[-1][1]:
                prev_idx = stack[-1][0]
                output[prev_idx] = idx - prev_idx
                stack.pop()
            stack.append((idx, temp))
        return output