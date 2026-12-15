# METCS526 Final Exam
All the code, input files and screenshots for the BU MET CS 526 final exam are uploaded here.


**Note: All the programs require read_check.py for them to run**


**Problem 1:**


**HOW TO RUN:** Locate the directory with the code and test files then run:


*python3 ski.py ski_input1.txt*


*python3 ski.py ski_input2.txt*


*python3 ski.py ski_input3.txt*


*python3 ski.py ski_input4.txt*


*python3 ski.py ski_input5.txt*


*python3 ski.py ski_input6.txt*


*python3 ski.py ski_input7.txt*


*python3 ski.py ski_input8.txt*

**See output: Example1**


Key idea:
Every cell of the mountain is a node. There is a directed edge from a cell to each of its neighbors, horizontally, vertically or diagonally, whose altitude is strictly lower. Since every edge goes strictly downhill, the graph can never have a cycle. To avoid checking the edges of the grid, the grid is stored as one flat list with an extra border of cells that are higher than any real cell, so a border cell is never a lower neighbor. The 8 neighbors of a cell are then always at the same 8 fixed offsets in the list.


Order in which the cells are processed:
The cells are sorted by altitude from lowest to highest. This is a topological order of the graph, so every lower neighbor of a cell is processed before the cell itself. *dist[c]* is the length of the longest run that starts at cell *c*. When a cell is processed, look at its 8 neighbors. For each neighbor that is lower, *dist[neighbor] + 1* is a possible run, so keep the largest one. If no neighbor is lower, the cell is a bottom and *dist* is 0. Because the lower neighbors are already finished, each cell is done in one look. The answer is the largest *dist* over all cells, which is the number of cells on the path minus one.


**Problem 2:**


**HOW TO RUN:** Locate the directory with the code and test files then run:


*python3 flood.py flood_1.txt*


*python3 flood.py flood_2.txt*


*python3 flood.py flood_3.txt*


*python3 flood.py flood_4.txt*


*python3 flood.py flood_5.txt*


*python3 flood.py flood_6.txt*


*python3 flood.py flood_7.txt*


*python3 flood.py flood_8.txt*


*python3 flood.py flood_9.txt*


*python3 flood.py flood_10.txt*


*python3 flood.py flood_11.txt*


*python3 flood.py flood_12.txt*

**See output: Example2.1 through Example2.2**


Key Idea:
Each time unit, fix the largest unfixed crack. The water added this time unit is the total size of the cracks left unfixed, so removing the largest one makes this time unit's water as small as possible. It is also the best for the future, as every unfixed crack grows by 1 each time unit, so all cracks grow the same and the order of their sizes never changes. If one fixes a smaller crack now and the larger one later, swapping the two choices makes the unfixed total smaller or equal in every time unit in between and the same afterwards. So fixing the largest crack is never worse at any time unit, which gives the least flooding (the latest flood if one can't be avoided, and the smallest maximum water otherwise).


Time optimization:
The cracks are kept in a heap (heapq, used as a max-heap by storing negative values), so finding and removing the largest crack is O(log n) instead of searching the whole list. Growing every crack by 1 each time unit would be O(n) per step, so the cracks are never actually updated. A crack that appeared at time *a* with size *s* has size *s + (t - a)* at time *t*, so it is stored with the fixed key *s - a*. The heap order never changes, and the total size of all unfixed cracks is *key_sum + count * t*, where *key_sum* is kept up to date when a crack is added or fixed. This makes each time unit O(log n). When no cracks are unfixed, the program jumps straight to the time of the next crack and drains the water for all the skipped time units at once (this matters for inputs like flood_11 where the times are close to a billion). The whole program is O(n log n), and the files with about 1,000,000 cracks run in about 2 seconds.


**Problem 3: Paving the Park Trails Using Kruskal's Algorithm**


**HOW TO RUN:** Locate the directory with the code and test files then run:


*python3 park.py park_input1.txt*


*python3 park.py park_input2.txt*


*python3 park.py park_input3.txt*


*python3 park.py park_input4.txt*


*python3 park.py park_input5.txt*


*python3 park.py park_input6.txt*


*python3 park.py park_input7.txt*


*python3 park.py park_input8.txt*

**See output: Example3.1 through Example3.2**


Union-find structure:
Each site has a *parent*. At the start every site is its own parent, so every site is its own set. The *root* of a set is the site whose parent is itself. *find(x)* follows the parents from *x* up to the root. On the way back it points every site it passed straight at the root (path compression), so later finds are faster. *union(a, b)* finds the roots of *a* and *b*. If the roots are the same, *a* and *b* are already connected by paved trails, so paving this trail would make a **cycle**, and union returns False. Otherwise the root of the smaller set is pointed at the root of the larger set (union by size), joining the two sets, and union returns True.


Algorithm:
Read the sites and all the trails. Sort the trails by cost with sorted(), which is stable, so trails with the same cost keep their input order. Go through the trails from cheapest to most expensive. For each trail call union on its two sites. If union returns True, the trail joins two separate groups, so pave it: add it to the list and add its cost to the total. If it returns False, the trail would make a cycle (this also skips a trail that names the same site twice and a repeated trail between sites already connected), so skip it. A tree on *V* sites has *V - 1* trails, so stop as soon as *V - 1* trails are paved, since then every site is connected. If the trails run out before that, the park can't be connected and "Cannot connect all sites" is printed. A park with a single site needs 0 trails, so the result is an empty list and a total cost of 0.
