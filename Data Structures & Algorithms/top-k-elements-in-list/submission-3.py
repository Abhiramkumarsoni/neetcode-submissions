class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        new_dict={i:nums.count(i) for i in set(nums)}
        sorted_dictionay=sorted(new_dict.items(),key=lambda x:x[1],reverse=True)
        result=[]
        for key, value in sorted_dictionay:
            result.append(key)
        return result[:k]
