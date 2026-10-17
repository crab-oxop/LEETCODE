#Overcomplicated Again
class Solution(object):
    def plusOne(self, digits):
        num = 0
        arr = []
        count = 0
        for i in range (len(digits)):
            num = digits[i] * (10 ** (len(digits) - (i+1))) + num
            if(digits[i] != 9):
                count += 1
        num += 1        
        x = num
        length = len(digits)
        if count == 0:
            length += 1
        arr = [0] * length
        for i in range (length-1, -1, -1):
            arr[i] = x % 10
            x = x // 10
        return arr
#Simple Ver
class Solution(object):
    def plusOne(self, digits):
        if(digits[len(digits) - 1] != 9):
            digits[len(digits) - 1] += 1
            return digits
        for i in range (len(digits) - 1, -1, -1):
            if (digits[i] == 9):
                digits[i] = 0
            else:
                digits[i] += 1
                return digits
        digits.insert(0, 0)
        digits[0] = 1
        return digits
