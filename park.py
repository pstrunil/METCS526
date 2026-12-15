from read_check import get_input_lines

class UnionFind:
    def __init__(self, items):
        self.parent = {thing: thing for thing in items}
        self.size = {thing: 1 for thing in items}

    def find(self, x):
        root = x
        while self.parent[root] != root:
            root = self.parent[root]
        while self.parent[x] != root: #path compression
            self.parent[x], x = root, self.parent[x]
        return root

    def union(self, a, b):
        ra, rb = self.find(a), self.find(b)
        if ra == rb:
            return False #same set already means this trail would make a cycle
        if self.size[ra] < self.size[rb]: #union by size
            ra, rb = rb, ra
        self.parent[rb] = ra
        self.size[ra] += self.size[rb]
        return True

def kruskal(sites, trails):
    uf = UnionFind(sites)
    order = sorted(range(len(trails)), key=lambda k: trails[k][2]) #ties keep input order
    chosen = []
    total = 0
    needed = len(sites) - 1
    for k in order:
        if len(chosen) == needed:
            break #every site is connected
        a, b, cost, text = trails[k]
        if uf.union(a, b):
            chosen.append(text)
            total += cost
    if len(chosen) < needed:
        return None
    return chosen, total

lines = [line for line in get_input_lines() if line.strip()]
sites = list(dict.fromkeys(lines[0].split()))
trails = []
for line in lines[1:]:
    a, b, c = line.split()
    trails.append((a, b, int(c), " ".join([a, b, c])))
result = kruskal(sites, trails)
if result is None:
    print("Cannot connect all sites")
else:
    chosen, total = result
    print("Trails to pave:")
    for t in chosen:
        print("  " + t)
    print("Total cost:", total)
