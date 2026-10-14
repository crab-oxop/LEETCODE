#Ver with Duplicate array
class Solution(object):
    def removeDuplicates(self, nums):
        prev = -999999
        arr = []
        count = 0
        xx = 0
        x = len(nums)
        while count < len(nums):
            if prev == nums[count]:
                prev = nums[count]
                nums[count] = -123456789
                xx += 1   
            else:
                prev = nums[count]            
            count += 1
        nums[:] = [y for y in nums if y != -123456789]

        return (x - xx)

#Non-Dupe Array and Simpler Code
class Solution(object):
    def removeDuplicates(self, nums):
        new = 0
        prev = -999999999
        for i in range (len(nums)):
            if(nums[i] > prev):
                nums[new] = nums[i]
                new += 1
                prev = nums[i]
        return new
                
        



        