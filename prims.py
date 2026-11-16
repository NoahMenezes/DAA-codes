INF = 999999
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

n = len(cost)

def fmt_S(S):
    return "[" + ", ".join("T" if x else "F" for x in S) + "]"

def fmt_dist(dist):
    return "[" + ", ".join("INF" if x == INF else str(x) for x in dist) + "]"

def fmt_parent(parent):
    return "[" + ", ".join("-1" if p == -1 else str(p + 1) for p in parent) + "]"

def get_path(parent, dest):
    path = []
    curr = dest
    while curr != -1:
        path.append(str(curr + 1))
        curr = parent[curr]
    return " -> ".join(reversed(path))

# Initial State
S = [False] * n
distance = [0] + [cost[0][j] for j in range(1, n)]
parent = [-1] * n

print("Initial:")
print("S        =", fmt_S(S))
print("distance =", fmt_dist(distance))
print("Parent   =", fmt_parent(parent))

# Step 1: Select starting vertex 1 (index 0)
S[0] = True
for j in range(1, n):
    if cost[0][j] != INF:
        parent[j] = 0

print("\n1) u = 1")
print("S        =", fmt_S(S))
print("distance =", fmt_dist(distance))
print("Parent   =", fmt_parent(parent))

# Steps 2 to n
for step in range(2, n + 1):
    min_val = INF
    u = -1
    for i in range(n):
        if not S[i] and distance[i] < min_val:
            min_val = distance[i]
            u = i

    S[u] = True
    for v in range(n):
        if not S[v] and cost[u][v] < distance[v]:
            distance[v] = cost[u][v]
            parent[v] = u

    print(f"\n{step}) u = {u + 1}")
    print("S        =", fmt_S(S))
    print("distance =", fmt_dist(distance))
    print("Parent   =", fmt_parent(parent))

# Final Summary Table (matching notebook format)
print("\nSource\tdest\tdistance\tpath")
for dest in range(1, n):
    print(f"1\t{dest + 1}\t{distance[dest]}\t\t{get_path(parent, dest)}")

print(f"\nMinimum Cost = {sum(distance[1:])}")