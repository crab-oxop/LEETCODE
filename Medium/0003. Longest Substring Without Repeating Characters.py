class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        maxLength = 0
        sub = set()
        right = 0        
        for left in range(len(s)):
            while(right < len(s) and s[right] not in sub):
                sub.add(s[right])
                right += 1
            if(s[left] in sub):
                sub.remove(s[left])            
            maxLength = max(right-left, maxLength)
        return maxLength
                

        