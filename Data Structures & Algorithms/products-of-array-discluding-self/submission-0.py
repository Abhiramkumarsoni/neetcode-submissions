import numpy as np
class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        result=[]
        for i in range(len(nums)):
            a=nums[:i]+nums[:i]
            b=np.prod(np.array(a))

            result.append(b)
        return result




        