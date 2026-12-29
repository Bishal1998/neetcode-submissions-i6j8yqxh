class Solution:
    def maxArea(self, heights: List[int]) -> int:

        i, j, area = 0, len(heights) - 1, 0

        while i < j:
            length = j - i
            height = min(heights[j], heights[i])

            area = max(length * height, area)

            if heights[i] < heights[j]:
                i += 1
            else:
                j -= 1
        return area
        