class Solution:
    def search(self, nums: list[int], target: int) -> int:
        left = 0
        right = len(nums)-1
        while left < right:
            mid = (left + right) // 2
            if(nums[mid] < nums[right]):
                right = mid
            elif(nums[mid] > nums[right]):
                left = mid+1

        bottom = len(nums)-1
        top = 0
        if(target <= nums[bottom]):
            top = left
        else:
            bottom = left
        while top < bottom:
            print (mid, top, bottom)
            mid = (top + bottom) // 2
            if(target > nums[mid]):
                top = mid+1
            else:
                bottom = mid
        if(nums[top] == target):
            return top
        return -1


        