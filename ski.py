from read_check import get_input_lines

def longest_run(m, n, heights): #pad the grid with a border that is higher than any real cell, so a border cell is never a lower neighbor and no bounds checks are needed
    w = n + 2
    big = 1 << 40
    h = [big]*((m + 2)*w)
    for i in range(m):
        h[(i + 1)*w + 1: (i + 1)*w + 1 + n] = heights[i*n: (i + 1)*n]
    offsets = [-w - 1, -w, -w + 1, -1, 1, w - 1, w, w + 1]
    cells = [(i + 1)*w + j + 1 for i in range(m) for j in range(n)] #go thru cells from lowest to highest altitude
    cells.sort(key=h.__getitem__)
    dist = [0]*len(h) #dist(c) is the longest run starting at cell c
    best = 0
    for c in cells:
        hc = h[c]
        d = 0
        for place in offsets:
            nb = c + place
            if h[nb] < hc and dist[nb] >= d:
                d = dist[nb] + 1
        dist[c] = d
        if d > best:
            best = d
    return best

lines = get_input_lines()
tokens = " ".join(lines).split()
m, n = int(tokens[0]), int(tokens[1])
heights = [int(x) for x in tokens[2:2 + m*n]]
print(longest_run(m, n, heights))