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
