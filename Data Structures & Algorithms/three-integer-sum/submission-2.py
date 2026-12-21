class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        result = []
        nums.sort()

        for index, num in enumerate(nums):
            if index > 0 and num == nums[index - 1]:
                continue
            left = index + 1
            right = len(nums) - 1

            while left < right: 
                target = -num
                total = nums[left] + nums[right]

                if total == target:
                    result.append([num, nums[left], nums[right]])
                    left += 1
                    right -= 1

                    while left < right and nums[left] == nums[left-1]:
                        left += 1

                    while left < right and nums[right] == nums[right+1]:
                        right -=1

                elif total < target:
                    left += 1
                else:
                    right -= 1
                


        return result
                

