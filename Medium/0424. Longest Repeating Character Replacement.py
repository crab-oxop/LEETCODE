from string import ascii_uppercase

class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        count = {ch: 0 for ch in ascii_uppercase}
        left = 0
        best = 0
        for right in range(len (s)):
            count[s[right]] += 1
            while (right-left +1) - max(count.values()) > k:
                count[s[left]] -= 1
                left += 1
            best = max(best, right-left + 1)
        return best

        




        