INF = float('inf')

cost_matrix = [
    [0,   18,  16,  INF, INF, INF, INF, INF],
    [22,  0,   INF, INF, 14,  14,  INF, 17 ],
    [26,  35,  0,   12,  INF, 23,  INF, 27 ],
    [33,  10,  INF, 0,   21,  INF, INF, 34 ],
    [INF, INF, 26,  35,  0,   29,  INF, 34 ],
    [11,  34,  10,  INF, INF, 0,   INF, 34 ],
    [27,  20,  INF, INF, 16,  INF, 0,   24 ],
    [24,  23,  23,  INF, 26,  22,  21,  0  ]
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