class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        poop = set()
        starts = []
        for n in nums:
            poop.add(n)
        for n in poop:
            if n-1 not in poop:
                starts.append(n)
        counter = 1
        maxD = 0
        for i in range (len(starts)):
            while starts[i] + 1 in poop:
                counter += 1
                starts[i] +=1
            if counter > maxD:
                maxD = counter
            counter = 1
        return maxD



