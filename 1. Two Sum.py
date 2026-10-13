#Iteration Ver
class Solution(object):
    def twoSum(self, nums, target):
        sum = 0
        for i in range (len(nums)):
            sum = nums[i]
            for j in range (i+1, len(nums)):
                sum += nums[j]
                if sum == target:
                    return i, j
                sum = nums[i]

#Hashmap Ver
class Solution(object):
    def twoSum(self, nums, target):
        hash = {}
        for i in range (0, len(nums)):
            hash[nums[i]] = i+1
        for i in range (0, len(nums)):
            if ((target - nums[i]) in hash) and (hash.get(target - nums[i])-1 != i):
                return i, hash.get(target - nums[i])-1
                
 