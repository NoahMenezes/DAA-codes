INF = float('inf')

cost_matrix = [
    [0,   11,  INF, INF, INF, INF, INF, INF],
    [34,  0,   INF, 33,  30,  60,  89,  91 ],
    [INF, INF, 0,   INF, INF, 62,  22,  50 ],
    [83,  INF, 64,  0,   INF, INF, 51,  INF],
    [INF, 29,  80,  INF, 0,   13,  71,  INF], # Note: Row 5, Col 8 was scribbled out in the image
    [INF, 48,  71,  INF, INF, 0,   70,  INF], # Note: Row 6, Col 2 has 48 written above 34
    [INF, INF, INF, 88,  INF, 46,  0,   64 ],
    [68,  INF, 58,  32,  38,  33,  13,   0  ]  # Note: Row 8, Col 7 looks like 3 (or 13)
]

def print_step(step_num, u_val, S, dist):
    print(f"Step {step_num}   u = {u_val}")
    for i in range(len(S)):
        s_part = f"S[{i+1}] = {'true' if S[i] else 'false'}"
        d_val = 'INF' if dist[i] == INF else int(dist[i])
        d_part = f"dist[{i+1}] = {d_val}"
        print(f"        {s_part:<18} {d_part}")
    print()

def get_path(parent, dest):
    path = []
    curr = dest
    while curr != -1:
        path.append(str(curr + 1))
        curr = parent[curr]
    return " -> ".join(reversed(path))

def dijkstra(cost, v=0):
    n = len(cost)
    S = [False] * n
    dist = [INF] * n
    parent = [-1] * n

    # Step 1: Initialize from source v = 1 (index 0)
    S[v] = True
    dist[v] = 0
    for i in range(n):
        if i != v and cost[v][i] != INF:
            dist[i] = cost[v][i]
            parent[i] = v

    print_step(1, v + 1, S, dist)

    # Steps 2 to n
    for step in range(2, n + 1):
        min_d = INF
        u = -1
        for i in range(n):
            if not S[i] and dist[i] < min_d:
                min_d = dist[i]
                u = i

        S[u] = True
        for w in range(n):
            if not S[w] and dist[w] > dist[u] + cost[u][w]:
                dist[w] = dist[u] + cost[u][w]
                parent[w] = u

        print_step(step, u + 1, S, dist)

    # Final Shortest Path Table (Src | dest | L | P)
    print(f"{'Src':<6} {'dest':<6} {'L':<6} {'P'}")
    for dest in range(n):
        length_str = 'INF' if dist[dest] == INF else str(int(dist[dest]))
        print(f"{v + 1:<6} {dest + 1:<6} {length_str:<6} {get_path(parent, dest)}")

dijkstra(cost_matrix, v=0)