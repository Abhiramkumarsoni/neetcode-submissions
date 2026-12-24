class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        new_dict={i:i.count(i) for i in set(nums)}
        sorted_dictionay=sorted(new_dict,key=lambda x:x[1],reverse=True)
        result=[]
        for key, value in sorted_dictionay.items():
            rusult.append(key)
        return result[:k]
