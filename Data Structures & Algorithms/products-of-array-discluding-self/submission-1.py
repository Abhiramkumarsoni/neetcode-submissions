from typing import List
import numpy as np

class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        result = []

        for i in range(len(nums)):
            temp = nums.copy()
            temp.pop(i)

            result.append(np.prod(temp))

        return result