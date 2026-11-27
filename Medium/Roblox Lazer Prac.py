#Roblox Prac
def solution(n, m, r, c, laser_rows, laser_cols):
    # n x m grid. Robot starts at (r, c); the start cell is always safe.
    # Each laser row / laser column is deadly along its whole length.
    # The robot picks ONE of 4 directions and walks straight.
    # Return the max number of steps it can take before it would
    # leave the grid or step onto a laser row/col.
    max = 0
    #up
    distance = 0
    spawnR = r
    spawnC = c
    while (not (spawnR in laser_rows)) and spawnR < n:
        spawnR+=1
        distance +=1
    if distance > max:
        max = distance
    distance = 0
    spawnR = r
    while (not (spawnR in laser_rows)) and spawnR >= 0:
        spawnR-=1
        distance +=1
    if distance > max:
        max = distance
    distance = 0
    while (not (spawnC in laser_cols)) and spawnC < m:
        spawnC+=1
        distance +=1
    if distance > max:
        max = distance
    distance = 0
    spawnC = c
    while (not (spawnC in laser_cols)) and spawnC >= 0:
        spawnC-=1
        distance +=1
    if distance > max:
        max = distance
    return max -1


tests = [
    ((5, 5, 2, 2, [0], [4]), 2),
    ((5, 5, 2, 2, [], []), 2),
    ((1, 1, 0, 0, [], []), 0),
    ((3, 7, 1, 0, [], [3]), 2),
    ((6, 4, 0, 3, [3], [0]), 2),
    ((4, 4, 1, 1, [0, 2], [0, 2]), 0),
    ((10, 3, 0, 1, [], []), 9),
]
for args, want in tests:
    got = solution(*args)
    print("OK  " if got == want else "FAIL", args, "got", got, "want", want)