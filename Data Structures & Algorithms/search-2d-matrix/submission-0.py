class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        
        numrows = len(matrix)
        numcolumns = len(matrix[0])

        low = 0
        high = numrows - 1

        while low <= high:

            mid = low + (high-low) // 2

            first = matrix[mid][0]
            last = matrix[mid][-1]

            if first <= target <= last:
                lowcol = 0
                highcol = len(matrix[mid]) - 1
                
                while lowcol <= highcol:
                    midcol = lowcol + (highcol - lowcol) // 2
                    if matrix[mid][midcol] == target:
                        return True
                    elif matrix[mid][midcol] < target:
                        lowcol = midcol + 1
                    else:
                        highcol = midcol - 1
                
                return False 
                
            elif target < first:
                high = mid - 1
            elif target > last:
                low = mid + 1

        return False


