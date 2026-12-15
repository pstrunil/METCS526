import heapq
from read_check import get_input_lines

def simulate(threshold, drain, cracks):
    heap = []
    key_sum = 0 #total size at time is keysum + count*t
    water = 0
    max_water = 0
    i = 0
    n = len(cracks)
    t = 0
    while i < n or heap:
        if not heap: #no unfixed cracks, so jump to the next crack while water drains.
            next = cracks[i][0]
            if next > t:
                water = max(0, water - drain*(next - t))
                t = next
        while i < n and cracks[i][0] == t:
            key = cracks[i][1] - t
            heapq.heappush(heap, -key)
            key_sum += key
            i += 1
        key_sum += heapq.heappop(heap) #fix the largest crack
        water = max(0, water + key_sum + len(heap)*t - drain)
        if water >= threshold:
            return f"FLOOD\n{t}\n{water}"
        if water > max_water:
            max_water = water
        t +=1
    return f"SAFE\n{max_water}"

lines = [line for line in get_input_lines() if line.strip()]
n = int(lines[0])
threshold = int(lines[1])
drain = int(lines[2])
cracks = []
for line in lines[3:3 + n]:
    a, s = line.split()
    cracks.append((int(a), int(s)))
print(simulate(threshold, drain, cracks))
