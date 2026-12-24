import numpy as np
class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0


        shifted_nums = np.diff(np.array(nums))

        longest = 1
        current = 1

        for i in shifted_nums:
            if i == 1:
                current += 1
            else:
                current = 1

            longest = max(longest, current)

        return longest