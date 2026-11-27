class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        d = {}
        for s, e in intervals:
            d[s] = max(d.get(s, e), e)

        keys = sorted(d)
        newInterval = []
        i = 0
        while i < len(keys) -1:
            if d[keys[i]] >= keys[i+1]:
                if d[keys[i]] <= d[keys[i+1]]:
                    d[keys[i]] = d[keys[i+1]]                  
                del d[keys[i+1]]
                keys.pop(i+1)
                i-=1
            i+=1
        for key in keys:
            newInterval.append([key, d[key]])
        return newInterval


        
        