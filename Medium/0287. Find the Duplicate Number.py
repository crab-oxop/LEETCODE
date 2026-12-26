class Solution:
    def findDuplicate(self, nums: list[int]) -> int:
        p = set()
        for i in range (len(nums)):
            temp = len(p)
            p.add(nums[i])
            if temp == len(p):
                return nums[i]
        return 0
        