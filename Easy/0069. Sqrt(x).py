#Review later, algo might be important
class Solution(object):
    def mySqrt(self, x):
        guess = x/2
        if x == 0:
            return 0
        if x == 1:
            return 1
        for i in range (20):
            guess = 0.5 * (guess + (x / guess))
        return math.trunc(guess)
        