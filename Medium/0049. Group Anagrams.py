#Apprently this is super inefficient
import string
class Solution(object):
    def groupAnagrams(self, strs):
        letter = {}
        for i in range (len(strs)):
            count = {char: 0 for char in string.ascii_lowercase}
            for j in range (len(strs[i])):
                count[strs[i][j]] += 1
            signature = tuple(sorted(count.items()))
            if signature not in letter:
                letter[signature] = []
            letter[signature].append(strs[i])
        return list(letter.values())
#Slightly better version, but still not great
import string
class Solution(object):
    def groupAnagrams(self, strs):
        letter = {}
        for i in range (len(strs)):
            count = [0] * 26
            for j in range (len(strs[i])):
                count[ord(strs[i][j]) - ord('a')] += 1
            signature = tuple(count)
            if signature not in letter:
                letter[signature] = []
            letter[signature].append(strs[i])
        return list(letter.values())

