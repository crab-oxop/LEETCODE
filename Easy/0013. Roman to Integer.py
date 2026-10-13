#Slow
class Solution(object):
    def romanToInt(self, s):
        count = {}
        count['M'] = 0
        count['D'] = 0
        count['C'] = 0
        count['L'] = 0
        count['X'] = 0
        count['V'] = 0
        count['I'] = 0
        count['IV'] = 0
        count['IX'] = 0
        count['XL'] = 0
        count['XC'] = 0
        count['CD'] = 0
        count['CM'] = 0
        for i in range (0, len(s)):
            count[s[i]] += 1

        for i in range (0, len(s)-1):
            if s[i:i+2] in count:
                count[s[i:i+2]] += 1
        return count['M'] * 1000 + count['D'] * 500 + count['C'] * 100 + count['L'] * 50 + count['X'] * 10 + count['V'] * 5 + count['I'] + count['IV'] * (-2) + count['IX'] * (-2) + count['XL'] * (-20) + count['XC'] * (-20) + count['CD'] * (-200) + count['CM'] * (-200)

#Should be faster but like I don't know, Leetcode timer tweaking
class Solution(object):
    def romanToInt(self, s):
        total = 0
        val = {}
        val['I'] = 1
        val['V'] = 5
        val['X'] = 10
        val['L'] = 50
        val['C'] = 100
        val['D'] = 500
        val['M'] = 1000
        for i in range (0, len(s)):
            total = total + val[s[i]]
        for i in range (0, len(s)-1):
            if val[s[i]] < val[s[i+1]]:
                total -= (2 * (val[s[i]])) 
        return total

        
        


        
        