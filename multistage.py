INF = float('inf')

cost_matrix = [
    [INF,  11,   1,   4,   1, INF, INF, INF, INF, INF, INF, INF, INF, INF, INF],
    [INF, INF, INF, INF, INF,  11,   4,   5,   3, INF, INF, INF, INF, INF, INF],
    [INF, INF, INF, INF, INF,  12,  13,   5,   1, INF, INF, INF, INF, INF, INF],
    [INF, INF, INF, INF, INF, INF,  15,  INF, 12, INF, INF, INF, INF, INF, INF], 
    [INF, INF, INF, INF, INF,  10,  11,  12,  14, INF, INF, INF, INF, INF, INF], 
    [INF, INF, INF, INF, INF, INF, INF, INF, INF,  13,  10,   6,  11,   9, INF], 
    [INF, INF, INF, INF, INF, INF, INF, INF, INF,   1,  14,   7, INF,  14, INF], 
    [INF, INF, INF, INF, INF, INF, INF, INF, INF,   3,  12,  11,  13, INF, INF], 
    [INF, INF, INF, INF, INF, INF, INF, INF, INF,   8,  12,   6, INF,   2, INF], 
    [INF, INF, INF, INF, INF, INF, INF, INF, INF, INF, INF, INF, INF, INF,   8], 
    [INF, INF, INF, INF, INF, INF, INF, INF, INF, INF, INF, INF, INF, INF,   8], 
    [INF, INF, INF, INF, INF, INF, INF, INF, INF, INF, INF, INF, INF, INF,  11], 
    [INF, INF, INF, INF, INF, INF, INF, INF, INF, INF, INF, INF, INF, INF,   1], 
    [INF, INF, INF, INF, INF, INF, INF, INF, INF, INF, INF, INF, INF, INF,   6], 
    [INF, INF, INF, INF, INF, INF, INF, INF, INF, INF, INF, INF, INF, INF, INF], 
]

stage = [1, 2, 2, 2, 2, 3, 3, 3, 3, 4, 4, 4, 4, 4, 5]
n = len(cost_matrix)

def print_matrix(mat):
    print("     " + "".join(f"{j+1:<4}" for j in range(n)))
    print("    " + "_" * (4 * n))
    for i in range(n):
        row_str = f"{i+1:<3}| "
        for j in range(n):
            val = str(mat[i][j]) if mat[i][j] != INF else ""
            row_str += f"{val:<4}"
        print(row_str)
    print()

def fgraph(mat):
    fcost = [INF] * n
    d = [-1] * n
    fcost[n - 1] = 0

    print("FORWARD GRAPH (FGraph):")
    print(f"cost({stage[n-1]}, {n}) = 0\n")

    for st in range(4, 0, -1):
        for v in range(n):
            if stage[v] == st:
                choices = []
                for u in range(n):
                    if mat[v][u] != INF:
                        w = mat[v][u]
                        choices.append(f"{w}+{int(fcost[u])}")
                        if w + fcost[u] < fcost[v]:
                            fcost[v] = w + fcost[u]
                            d[v] = u
                expr = ", ".join(choices)
                print(f"cost({st}, {v+1}) = min{{{expr}}} = {int(fcost[v])}   |   d({st}, {v+1}) = {d[v]+1}")
        print()

    path = [0]
    while path[-1] != n - 1:
        path.append(d[path[-1]])

    weights = [mat[path[i]][path[i + 1]] for i in range(len(path) - 1)]
    print("Path =", " -> ".join(str(x + 1) for x in path))
    print(f"Mincost = {' + '.join(map(str, weights))} = {int(fcost[0])}\n")

def bgraph(mat):
    bcost = [INF] * n
    d = [-1] * n
    bcost[0] = 0

    print("BACKWARD GRAPH (BGraph):")
    print(f"bcost({stage[0]}, 1) = 0\n")

    for st in range(2, 6):
        for v in range(n):
            if stage[v] == st:
                choices = []
                for u in range(n):
                    if mat[u][v] != INF:
                        w = mat[u][v]
                        choices.append(f"{int(bcost[u])}+{w}")
                        if bcost[u] + w < bcost[v]:
                            bcost[v] = bcost[u] + w
                            d[v] = u
                expr = ", ".join(choices)
                print(f"bcost({st}, {v+1}) = min{{{expr}}} = {int(bcost[v])}   |   d({st}, {v+1}) = {d[v]+1}")
        print()

    path = [n - 1]
    while path[-1] != 0:
        path.append(d[path[-1]])
    path.reverse()

    weights = [mat[path[i]][path[i + 1]] for i in range(len(path) - 1)]
    print("Path =", " -> ".join(str(x + 1) for x in path))
    print(f"Mincost = {' + '.join(map(str, weights))} = {int(bcost[n - 1])}")

print_matrix(cost_matrix)
fgraph(cost_matrix)
bgraph(cost_matrix)