class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        uni_num = list(map(int, set(nums)))
        uni_num.sort()
        uni_num = uni_num[-k:]
        return uni_num
