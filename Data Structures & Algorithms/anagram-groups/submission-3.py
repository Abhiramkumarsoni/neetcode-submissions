class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        result = []

        for i in range(len(strs)):
            b = []
            a = strs[i]

            for j in range(len(strs)):
                if sorted(strs[j]) == sorted(a):
                    b.append(strs[j])

            if b not in result:
                result.append(b)

        return result


