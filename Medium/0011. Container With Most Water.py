class Solution:
    def maxArea(self, height: list[int]) -> int:
        gap = len(height) - 1
        maxV = 0
        left = 0
        while gap != 0:
            shorter = min(height[left], height[left + gap])
            maxV = max(shorter * gap, maxV)
            if(height[left] < height[left + gap]):
                left += 1
            gap -= 1
        return maxV



        