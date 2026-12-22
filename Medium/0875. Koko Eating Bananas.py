class Solution:
    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        past = 0
        small = 0
        large = max(piles)
        temp = 999
        while large-small != 1:
            temp = 0
            past = small
            mid = ((small + large)//2)
            for el in piles:
                temp += -(- el // mid)
            if temp <= h:
                large = mid
            else:
                small = mid
        return large
        