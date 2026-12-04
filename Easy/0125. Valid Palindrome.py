class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = ("".join(char for char in s if char.isalnum())).lower()
        if(len(s) % 2 == 0):
            return s[0: int(len(s)/2)] == s[int(len(s)/2): ][::-1]
        else:
            return s[0: int(len(s)/2)] == s[int(len(s)/2) + 1: ][::-1]
        