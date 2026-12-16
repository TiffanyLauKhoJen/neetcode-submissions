class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack = []
        maxarea = 0
        for index, height in enumerate(heights):

            while stack and height < heights[stack[-1]]:
                popped_index = stack.pop()
                right_boundary = index
                if stack:
                    left_boundary = stack[-1]
                else:
                    left_boundary = -1
                area = heights[popped_index] * (right_boundary -                            left_boundary - 1)
                if area > maxarea: 
                    maxarea = area

            stack.append(index)

        while stack:
            popped_index = stack.pop()
            right_boundary = len(heights)
            if stack:
                left_boundary = stack[-1]
            else:
                left_boundary = -1
            area = heights[popped_index] * (right_boundary -                            left_boundary - 1)
            if area > maxarea: 
                maxarea = area


        return maxarea