class Solution:
    def robotSim(self, commands: list[int], obstacles: list[list[int]]) -> int:
        obs = set()
        for o in obstacles:
            obs.add((o[0], o[1]))
        dir = 0
        maxD = 0
        x = 0
        y = 0
        for i in range (0, len(commands)):
            if(commands[i] == -2):
                dir = (dir + 3) % 4
            elif (commands[i] == -1):
                dir = (dir + 1) % 4
            elif(dir%2 == 0):
                for j in range (0, commands[i]):
                    y += (dir * -1 + 1) * 1
                    if (x, y) in obs:
                        y -= (dir * -1 + 1) * 1
                        break
                    temp = x**2 + y**2
                    if(maxD < temp):
                        maxD = temp
            else:
                for j in range (0, commands[i]):
                    x += ((dir - 1) * -1 + 1) * 1
                    if (x, y) in obs:
                        x -= ((dir - 1) * -1 + 1) * 1
                        break
                    temp = x**2 + y**2
                    if(maxD < temp):
                        maxD = temp
        return maxD

