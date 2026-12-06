class Solution:
    def trap(self, height: list[int]) -> int:
        left = 0
        total = 0
        right = 0
        midpoint = 0
        while(right < len(height)):
            temp = 0
            while(height[left] >= height[right]):
                temp += height[left] - height[right]
                if(right == len(height) - 1):
                    midpoint = left
                    temp = 0
                    break
                right += 1
            left = right
            right +=1
            total += temp
        right  = len(height)-1
        left = right
        if midpoint == len(height)-1:
            return total
        while(right > midpoint):
            temp = 0
            while(height[right] > height[left]):
                temp += height[right] - height[left]
                if(left == midpoint):
                    temp = 0
                    break
                left -= 1
            right = left
            left -=1
            total += temp
        return total

















