class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
          
        hashset = set(nums)
        longest = 0
        for num in hashset:
            prev = num - 1
            if prev not in hashset:
                result = []
                result.append(num)
                nextnum = num + 1
                while nextnum in hashset:
                    result.append(nextnum)
                    nextnum += 1
                longest = max(longest, len(result))

        return longest