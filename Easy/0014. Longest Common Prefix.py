#Got good runtime on first submission!
class Solution(object):
    def longestCommonPrefix(self, strs):
        shortest = 9999999
        string = ""
        
        for i in range (len(strs)):
            if len(strs[i]) < shortest:
                shortest = len(strs[i])
        for i in range (shortest):
            letter = strs[0][i]
            for j in range (len(strs)):
                if strs[j][i] != letter:
                    return string
            string += letter
        return string