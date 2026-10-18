#NeetCode Question: Feels kind of inefficient for this solve
class Solution(object):
    def isAnagram(self, s, t):
        counts = {}
        countt = {}
        for i in range (len(s)):
            if (counts.get(s[i], 0) >= 1):
                counts[s[i]] += 1
            else:
                counts[s[i]] = 1
        for i in range (len(t)):
            if (countt.get(t[i], 0) >= 1):
                countt[t[i]] += 1
            else:
                countt[t[i]] = 1
        if counts == countt:
            return True
        return False
#Simpler but copied Algo from NeetCode
#Line 26 and Line 30 are new things to be aware of
import string
class Solution(object):
    def isAnagram(self, s, t):
        if(len(s) != len(t)):
            return False
        count = {char: 0 for char in string.ascii_lowercase}
        for i in range(len(s)):
            count[s[i]] += 1
            count[t[i]] -= 1
        if any (val != 0 for val in count.values()):
            return False
        return True