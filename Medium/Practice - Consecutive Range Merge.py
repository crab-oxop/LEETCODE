def solution(chunks):
    # chunks arrive one at a time, e.g. [[1,3],[6,8],[4,5]]
    # After EACH chunk, record the merged ranges so far.
    # Ranges merge if they overlap OR are consecutive: [1,3]+[4,5] → [1,5]
    # Return a list of snapshots.
    totalList = []
    for i in range (len(chunks)):
        lst = chunks[:i+1]
        d = {}
        for s, e in lst:
            d[s] = max(d.get(s, e), e)
        keys = sorted(d)
        i = 0
        while i < len(keys) - 1:
            if d[keys[i]] >= keys[i+1] - 1:
                if d[keys[i]] < d[keys[i+1]]:
                    d[keys[i]] = d[keys[i+1]]
                del d[keys[i+1]]
                keys.pop(i+1)
                i-=1
            i+=1
        templist = []
        for key in keys:
            templist.append([key, d[key]])
        totalList.append(templist)
    return totalList


tests = [
    ([[1,3],[6,8],[4,5]], [[[1,3]], [[1,3],[6,8]], [[1,8]]]),
    ([[5,5]], [[[5,5]]]),
    ([[1,2],[1,2]], [[[1,2]], [[1,2]]]),
    ([[10,12],[1,3],[4,9]], [[[10,12]], [[1,3],[10,12]], [[1,12]]]),
]
for args, want in tests:
    got = solution(args)
    print("OK  " if got == want else "FAIL", args, "got", got, "want", want)