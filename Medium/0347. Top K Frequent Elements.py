#Note this should be reviewed, I need to understand the concepts
from collections import defaultdict
class Solution(object):
    def topKFrequent(self, nums, k):
        hash = {}
        for i in range (len(nums)):
            if nums[i] not in hash:
                hash[nums[i]] = 1
            else:
                hash[nums[i]] += 1
        #defaultdict automatically fills all vals of None to 0
        flipped = defaultdict(list)

        #Bucket sort
        #Iterate through buckets
        for x, y in hash.items():
            flipped[y].append(x)

        
        #Pull vals out of bucket
        results = []
        counter = 0
        for i in range (len(nums), -1, -1):
            for num in flipped[i]:
                results.append(num)
                counter += 1
                if counter == k:
                    return results
        return results
            

        

        
        
        



        