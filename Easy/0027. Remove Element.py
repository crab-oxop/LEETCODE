#very simple solution, similar to 0026.
class Solution(object):
    def removeElement(self, nums, val):
        count = 0
        for i in range (len(nums)):
            if nums[i] != val:
                nums[count] = nums[i]
                count += 1
        return count
        