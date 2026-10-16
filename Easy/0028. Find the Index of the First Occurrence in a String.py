#Why was this so simple?
class Solution(object):
    def strStr(self, haystack, needle):
        index = haystack.find(needle)
        return index