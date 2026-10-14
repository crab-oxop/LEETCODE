#Failed Ver (attempt 2 hash)
class Solution(object):
    def isValid(self, s):
        bracket = {}
        bracket['('] = 2
        bracket['['] = 3
        bracket['{'] = 4
        bracket[')'] = 7
        bracket[']'] = 6
        bracket['}'] = 5
        for i in range (len(s)):
            counter = 0
            exists = 0
            if bracket[s[i]] == 7:
                for j in range (i, -1, -1):
                    counter += bracket[s[j]]
                    if(bracket[s[j]] == 2):
                        exists += 1
                        if(counter % 9 != 0):
                            return False
                if exists == 0:
                    return False
            elif bracket[s[i]] == 6: 
                for j in range (i, -1, -1):
                    counter += bracket[s[j]]
                    if(bracket[s[j]] == 3):
                        exists += 1
                        if(counter % 9 != 0):
                            return False
                if exists == 0:
                    return False
            elif bracket[s[i]] == 5:
                for j in range (i, -1, -1):
                    counter += bracket[s[j]]
                    if(bracket[s[j]] == 4):
                        exists += 1
                        if(counter % 9 != 0):
                            return False
                if exists == 0:
                    return False
        for i in range (len(s)-1, -1, -1):
            counter = 0
            exists = 0
            if bracket[s[i]] == 2:
                for j in range (i, len(s)):
                    counter += bracket[s[j]]
                    if(bracket[s[j]] == 7):
                        exists += 1
                        if(counter % 9 != 0):
                            return False
                if exists == 0:
                    return False
            elif bracket[s[i]] == 3: 
                for j in range (i, len(s)):
                    counter += bracket[s[j]]
                    if(bracket[s[j]] == 6):
                        exists += 1
                        if(counter % 9 != 0):
                            return False
                if exists == 0:
                    return False
            elif bracket[s[i]] == 4:
                for j in range (i, len(s)):
                    counter += bracket[s[j]]
                    if(bracket[s[j]] == 5):
                        exists += 1
                        if(counter % 9 != 0):
                            return False
                if exists == 0:
                    return False                   
        return True
#Corrected Ver (Hash + Stack)
class Solution(object):
    def isValid(self, s):
        stack = []
        hash = {}
        hash['('] = 3
        hash['{'] = 5
        hash['['] = 7
        hash[')'] = 6
        hash['}'] = 10
        hash[']'] = 14
        counter = 0

        for i in range (len(s)):
            if (hash[s[i]] % 2 == 1):
                counter += 1
                stack.append(s[i])
            else:
                if(len(stack) == 0 or (hash[s[i]] % hash[stack.pop()] != 0)):
                    return False
        if(counter != len(s) / 2):
            return False
        return True



        