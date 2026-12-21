# TLE
class Solution:
    def maxSlidingWindow(self, nums: list[int], k: int) -> list[int]:
        start = []
        for i in range(k):
            start.append(nums[i])
        m = max(start)
        maxA = []
        maxA.append(m)
        for i in range (len(nums) - k):
            if(k == 1):
                maxA.append(nums[i+1])
                continue
            if(nums[i+k] > m):
                m = nums[i+k]
            elif(m == nums[i]):
                temp = []
                for j in range(i+1, i+k+1):
                    temp.append(nums[j])
                m = max(temp)
            else:
                m = m
            maxA.append(m)
        return maxA

#Proper sol
class Solution:
    def maxSlidingWindow(self, nums: list[int], k: int) -> list[int]:
        dw = deque()
        result = []
        for i in range (len(nums)):
            while dw and (nums[i] > nums[dw[-1]]):
                dw.pop()
            dw.append(i)
            if dw[0] <= i-k:
                dw.popleft()
            if(i >= k-1):
                result.append(nums[dw[0]])
        return result


        

        