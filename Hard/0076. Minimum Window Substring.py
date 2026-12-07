from collections import Counter
from collections import defaultdict
from string import ascii_lowercase

class Solution:
    def minWindow(self, s: str, t: str) -> str:
        left = 0
        minS = 999999
        minR, minL = 9999, 9999
        c = {}
        for i in range(len(t)):
            if t[i] in c:
                c[t[i]] += 1
            else:
                c[t[i]] = 1
        d = defaultdict(int, {ch: 0 for ch in ascii_lowercase})
        for right in range (len(s)):
            d[s[right]] += 1
            while all(d[ch] >= n for ch, n in c.items()):
                if(right-left < minS):
                    minR = right
                    minL = left
                    minS = right-left
                d[s[left]] -= 1
                left += 1


        if(minR == 9999) and (minL == 9999):
            return ""                
        return(s[minL: minR+1])
                    

        