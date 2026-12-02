class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        maxD = 0
        smallest = 9999999999
        for i in range (len(prices)):
            if(prices[i] < smallest):
                smallest = prices[i]
                continue
            if(prices[i] - smallest > maxD):
                maxD = prices[i] - smallest
        return maxD