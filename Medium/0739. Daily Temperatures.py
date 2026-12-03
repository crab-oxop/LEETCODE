class Solution:
    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:
        cold = []
        output = [0] * len(temperatures)
        for i in range(0, len(temperatures)):                
            while cold and temperatures[i] > temperatures[cold[-1]]:
                j = cold.pop()
                output[j] = i-j
            cold.append(i)

        return output


        
        