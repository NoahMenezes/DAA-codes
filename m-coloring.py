def NextValue(k, G, x, m, n, nodes):
    while True:
        x[k] = (x[k] + 1) % (m + 1)
        if x[k] == 0:
            return
        nodes[0] += 1
        conflict = False
        for j in range(1, n + 1):
            if G[k][j] != 0 and x[k] == x[j]:
                conflict = True
                break
        if not conflict:
            return


def mColoring(k, G, x, m, n, solutions, nodes):
    while True:
        NextValue(k, G, x, m, n, nodes)
        if x[k] == 0:
            print(f"Backtrack at Vertex {k} | No valid color left | Vector x = {x[1:]}")
            return
        print(f"Assign Vertex {k} -> Color {x[k]} | Vector x = {x[1:]}")
        if k == n:
            print("Solution Found:", x[1:])
            solutions.append(x[1:])
        else:
            mColoring(k + 1, G, x, m, n, solutions, nodes)


n = 6
m = 3
G = [
    [0, 0, 0, 0, 0, 0, 0],
    [0, 0, 1, 1, 0, 0, 0],
    [0, 1, 0, 0, 0, 0, 1],
    [0, 1, 0, 0, 1, 1, 0],
    [0, 0, 0, 1, 0, 1, 0],
    [0, 0, 0, 1, 1, 0, 1],
    [0, 0, 1, 0, 0, 1, 0]
]
x = [0] * (n + 1)
solutions = []
nodes = [1]

print("Number of Nodes (n):", n)
print("Available Colors (m):", m)
mColoring(1, G, x, m, n, solutions, nodes)

print("\nTotal Valid Solutions:", len(solutions))
for idx, sol in enumerate(solutions, 1):
    print(f"Solution {idx}: x[1..6] = {sol}")

print("Total Nodes:", nodes[0])