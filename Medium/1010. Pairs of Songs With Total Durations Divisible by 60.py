class Solution:
    def numPairsDivisibleBy60(self, time: list[int]) -> int:
        record = {}
        output = 0
        for t in time:
            new = t % 60
            oppo = 60-new
            if(oppo in record):
                output += record[oppo]
            elif(oppo == 60 and 0 in record):
                output += record[0]
            if(new in record):
                record[new] +=1
            else:
                record[new] = 1
        return output

        