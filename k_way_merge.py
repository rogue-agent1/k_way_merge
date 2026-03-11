#!/usr/bin/env python3
"""K-Way Merge — merge k sorted sequences using a min-heap."""
import heapq
def k_way_merge(*sequences):
    heap = []
    iters = [iter(s) for s in sequences]
    for i, it in enumerate(iters):
        val = next(it, None)
        if val is not None: heapq.heappush(heap, (val, i))
    while heap:
        val, i = heapq.heappop(heap)
        yield val
        nxt = next(iters[i], None)
        if nxt is not None: heapq.heappush(heap, (nxt, i))
def merge_sorted_files(filenames, output):
    """Merge sorted files line by line."""
    files = [open(f) for f in filenames]
    heap = []
    for i, f in enumerate(files):
        line = f.readline().strip()
        if line: heapq.heappush(heap, (line, i))
    with open(output, 'w') as out:
        while heap:
            val, i = heapq.heappop(heap)
            out.write(val + '\n')
            line = files[i].readline().strip()
            if line: heapq.heappush(heap, (line, i))
    for f in files: f.close()
if __name__ == "__main__":
    a = [1,4,7,10]; b = [2,5,8,11]; c = [3,6,9,12]
    print(f"Merged: {list(k_way_merge(a, b, c))}")
    big = [list(range(i, 100, 7)) for i in range(7)]
    result = list(k_way_merge(*big))
    print(f"7-way merge sorted: {result == sorted(result)}, len={len(result)}")
