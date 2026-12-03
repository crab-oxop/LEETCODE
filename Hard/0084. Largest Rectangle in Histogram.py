class Solution:
    def largestRectangleArea(self, heights: list[int]) -> int:
        stack = []
        maxA = 0
        for i in range (len(heights)+1):
            if i < len(heights):
                h = heights[i]
            else:
                h = 0
            while stack and h < heights[stack[-1]]:
                temp = stack.pop()
                left = -1
                if stack:
                    left = stack[-1]
                area = (i-left-1) * heights[temp]
                maxA = max(maxA, area)
            stack.append(i)
        return maxA


        