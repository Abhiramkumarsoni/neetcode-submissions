
class Solution:
    def maxArea(self, heights: List[int]) -> int:
        area = []

        for i in range(len(heights)):
            for j in range(i + 1, len(heights)):
                width = j - i
                height = min(heights[i], heights[j])

                area.append(width * height)

        return max(area)
