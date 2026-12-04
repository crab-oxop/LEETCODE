class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        counter = 0
        for i in range(len(numbers)):
            while (target - numbers[i] <= numbers[len(numbers) - counter - 1]):
                if(target-numbers[i] ==  numbers[len(numbers) - counter - 1]):
                    return [i+1, len(numbers) - counter]
                else:
                    counter += 1
        return 0

        