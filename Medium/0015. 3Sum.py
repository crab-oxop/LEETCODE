class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        solutions = []
        nums.sort()
        for i in range (len(nums)):
            counter = len(nums)
            if i > 0 and nums[i] == nums[i-1]:
                continue
            for j in range(i+1, len(nums)):
                if j > i+1 and nums[j] == nums[j-1]:
                    continue
                while counter - 1 > j and (-1 * (nums[i] + nums[j]) <= nums[counter-1]):
                    if(nums[counter -1] + nums[i] + nums[j] == 0):
                        solutions.append([nums[i], nums[j], nums[counter-1]])
                        break
                    else:
                        counter -=1
        return solutions

        