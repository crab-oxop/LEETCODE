# Inefficient version of the solution, but it works. 
class Solution:
    def isRobotBounded(self, instructions: str) -> bool:
        dx, dy = 0, 0
        orientation = 2
        # 0 is south, 1 is west, 2 is north, 3 is east
        for i in range (len(instructions)):
            if instructions[i:i+1] == "G" and orientation % 2 == 0:
                dy += orientation - 1
            elif instructions[i:i+1] == "G" and orientation % 2 == 1:
                dx += orientation -2
            elif instructions[i:i+1] == "L":
                orientation = (orientation - 1) % 4
            else:
                orientation = (orientation + 1) % 4
            print(dx, ", ", dy, ", ", orientation)
        dx1, dy1, o1 = dx, dy, orientation
        for i in range (len(instructions)):
            if instructions[i:i+1] == "G" and orientation % 2 == 0:
                dy += orientation - 1
            elif instructions[i:i+1] == "G" and orientation % 2 == 1:
                dx += orientation -2
            elif instructions[i:i+1] == "L":
                orientation = (orientation - 1) % 4
            else:
                orientation = (orientation + 1) % 4
            print(dx, ", ", dy, ", ", orientation)

        if o1 == 2 and dx != 0 and dy != 0:
            return False
        elif(dx==0 and dy == 0):
            return True
        elif (dx == 0 and abs(dy) < abs(dy1)):
            return True
        elif (dy == 0 and abs(dx) < abs(dx1)):
            return True
        elif (dx1 != 0 and dy1 != 0) or (dx != 0 and dy != 0):
            return True
        return False

# More efficient version of the solution.
class Solution:
    def isRobotBounded(self, instructions: str) -> bool:
        dx, dy = 0, 0
        orientation = 2
        for i in range (len(instructions)):
            if instructions[i:i+1] == "G" and orientation % 2 == 0:
                dy += orientation - 1
            elif instructions[i:i+1] == "G" and orientation % 2 == 1:
                dx += orientation -2
            elif instructions[i:i+1] == "L":
                orientation = (orientation - 1) % 4
            else:
                orientation = (orientation + 1) % 4

        if orientation != 2 or (dx == 0 and dy == 0):
            return True
        return False



    
            


        