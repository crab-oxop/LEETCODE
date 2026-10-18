#Neetcode Question: Easy solve
class Solution(object):
    def containsDuplicate(self, nums):
        exist = {}
        for i in range (len(nums)):
            if nums[i] in exist:
                return True
            exist[nums[i]] = 1
        return False