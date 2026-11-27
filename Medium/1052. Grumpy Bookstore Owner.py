class Solution:
    def maxSatisfied(self, customers: list[int], grumpy: list[int], minutes: int) -> int:
        maxUnsatis = 0
        sad = 0
        startTime = 0
        total = 0
        for i in range (minutes):
            sad += customers[i] * grumpy[i]
            maxUnsatis = sad
        for i in range (minutes, len(customers)):
            sad += customers[i] * grumpy[i] - customers[i-minutes] * grumpy[i-minutes]
            if (sad > maxUnsatis):
                maxUnsatis = sad
                startTime = i - minutes +1 
        for i in range (0, startTime):
            total += customers[i] * ((grumpy[i] * - 1) +1)
        for i in range (startTime, startTime + minutes):
            total += customers[i]
        for i in range (startTime + minutes, len(customers)):
            total += customers[i] * ((grumpy[i] * - 1) +1)
        return total

        