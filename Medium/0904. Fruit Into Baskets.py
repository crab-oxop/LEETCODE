class Solution:
    def totalFruit(self, fruits: list[int]) -> int:
        gap = 0
        key = {}
        right = 0
        left = 0
        jump = 0
        for right in range (len(fruits)):
            if(fruits[right] in key):
                key[fruits[right]] += 1
            else:
                key[fruits[right]] = 1
            while len(key) > 2:
                key[fruits[left]] -= 1
                if key[fruits[left]] == 0:
                    del key[fruits[left]]
                left += 1
            gap = max(gap, right-left+1)           
        return gap

            
            
            
            

        