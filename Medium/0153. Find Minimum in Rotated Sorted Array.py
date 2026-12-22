class Solution:
    def findMin(self, nums: list[int]) -> int:
        left = 0
        right = len(nums)-1
        while left < right:
            mid = (left + right) // 2
            if (mid == 0 and nums[mid+1] > nums[mid]):
                print(mid, left, right)
                break
            if(nums[mid] < nums[right]):
                right = mid
            elif(nums[mid] > nums[right]):
                left = mid+1
        return nums[left]
            
        