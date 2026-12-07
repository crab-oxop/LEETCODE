from collections import Counter
class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        for i in range(len(s1)-1, len(s2)+2):
            if Counter(s1) == Counter(s2[i-len(s1)-1: i-1]):
                return True
        return False

        