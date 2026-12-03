class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        product = 1
        back = 1
        output = []
        count = 0
        for i in range (len(nums)):
            product *= nums[i]
            if(nums[i] == 0):
                count +=1
                continue
            back *= nums[i]
                
        for i in range (len(nums)):
            if(count > 1):
                output.append(0)
            elif(nums[i] == 0):
                output.append(int(back))
            else:
                output.append(int(product / nums[i]))
        return output

        