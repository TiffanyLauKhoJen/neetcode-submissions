class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:

        # Initialise two pointers at opposite ends of the sorted array
        # Space: O(1) - Only two index variables are stored
        left = 0
        right = len(numbers) - 1

        # Continue searching until the pointers meet
        # Time: O(n) - At least one pointer moves in every
        # unsuccessful iteration, requiring at most n-1 iterations
        while left < right:

            # Calculate the sum of the numbers at both pointers
            # Time: O(1), Space: O(1)
            total = numbers[left] + numbers[right]

            # If the total is greater than the target,
            # move the right pointer left to decrease the total
            # Time: O(1)
            if total > target:
                right -= 1

            # If the total is smaller than the target,
            # move the left pointer right to increase the total
            # Time: O(1)
            elif total < target:
                left += 1

            # If the total equals the target,
            # a matching pair is found, so terminate the loop
            else:
                break

        # Return both indices using 1-based indexing
        # Time: O(1), Space: O(1)
        return [left + 1, right + 1]


        # Overall Time Complexity: O(n)
        # - Both pointers start at opposite ends of the sorted array.
        # - At least one pointer moves towards the other in every
        #   unsuccessful iteration, requiring at most n-1 iterations.
        # - Each sum calculation, comparison and pointer movement
        #   takes O(1) time.
        # - Therefore, the overall time complexity is O(n).

        # Overall Space Complexity: O(1)
        # - Only three variables are maintained: left, right and total.
        # - The returned list contains only two indices.
        # - No additional data structures that grow with the input
        #   size are required.
        # - Therefore, the auxiliary space complexity is O(1).