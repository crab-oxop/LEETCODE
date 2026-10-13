#Low Efficiency Solution
class Solution(object):
    def isPalindrome(self, x):
        if x < 0:
            return False
        length = len(str(abs(x)))
        temp = x
        flipped = 0
        for i in range(0, length):
            flipped = flipped + (temp % 10) * (10 ** (length - i - 1))
            temp = temp / 10
        if x == flipped:
            return True
        return False

#High Efficiency Solution
class Solution(object):
    def isPalindrome(self, x):
        if x < 0:
            return False
        length = len(str(abs(x)))
        temp = x
        flipped = 0
        for i in range(0, length):
            flipped = flipped * 10 + (temp % 10) 
            temp = temp // 10
        return x == flipped



        
        