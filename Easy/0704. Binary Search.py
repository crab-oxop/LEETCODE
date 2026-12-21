class Solution:
    def search(self, nums: list[int], target: int) -> int:
        left = 0
        right = len(nums)
        while abs(left - right) > 1:
            if(target >= nums[(left + right) // 2]):
                left = (left + right) // 2
            else:
                right = (left + right) // 2
        if(nums[left] == target):
            return left
        return -1
        
        