#Overcomplicated, bad brain storming
class Solution(object):
    def lengthOfLastWord(self, s):
        hash = {}
        hash[' '] = 1
        counter = 0
        max = 0
        for i in range (len(s)-1, -1, -1):
            if s[i] in hash and hash[s[i]] == 1:
                counter = 0
            else:
                counter += 1
            if counter < max:
                return max
            max = counter
        return max
               