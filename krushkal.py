import heapq

INF = float('inf')

cost = [
    [INF, 68,  12,  49,  66,  17,  17,  INF,  69, 77],
    [68,  INF, 49,  29,  53,  79,  88,  61,  62,  15],
    [12,  49,  INF, INF, INF,  51, INF, INF,  82,  12],
    [49,  29,  INF, INF, 24,  68,  93,  95,  39,  99],
    [66,  53,  INF,  24,  INF, 53, 34,  14,  68,  76],
    [17,  79,  51,   68,  53, INF, 49,  11,  71,  58],
    [17,  88,  INF,  93, 34,  49,  INF, 29,  50,  23],
    [INF, 61,  INF,  95,  14,  11,  29, INF, 67,  11],
    [69,  62,  82,  39,  68,  71,  50,  67,  INF, 24],
    [77,  15,  12,  99,  76,  58,  23, 11,  24,  INF],
]

def find(parent, i):
    while parent[i] > 0:
        i = parent[i]
    return i

def Union(parent, i, j):
    parent[i] = j

def Kruskal(cost):
    n = len(cost)
    parent = [-1] * (n + 1)
    edges = []

    for i in range(n):
        for j in range(i + 1, n):
            if cost[i][j] != INF:
                heapq.heappush(edges, (cost[i][j], i + 1, j + 1))

    print("Initial:")
    print(f"parent = {parent[1:]}\n")

    step = 0
    mincost = 0
    mst_edges = []

    while step < n - 1 and edges:
        weight, u, v = heapq.heappop(edges)
        j = find(parent, u)
        k = find(parent, v)

        if j != k:
            step += 1
            mincost += weight
            Union(parent, j, k)
            mst_edges.append((u, v, weight))
            print(f"{step}) Edge = ({u}, {v}), weight = {weight} | mincost = {mincost}")
            print(f"   parent = {parent[1:]}\n")

    if step != n - 1:
        print("No Spanning Tree")
        return

    print(f"{'T':<5} | {'1':<5} {'2':<5} {'weight':<6}")
    for idx, (u, v, w) in enumerate(mst_edges, start=1):
        print(f"{idx:<5} | {u:<5} {v:<5} {w:<6}")

    print(f"\nMincost = {mincost}")

Kruskal(cost)