import networkx as nx
import matplotlib.pyplot as plt

n = int(input("Number of vertices: "))
edges = input("Enter edges (e.g. 1-2 1-3 2-3): ").replace(",", " ").split()
G = [[0] * (n + 1) for _ in range(n + 1)]
for e in edges:
    a, b = map(int, e.split("-"))
    G[a][b] = G[b][a] = 1

print("\nAdjacency Matrix:")
print("   " + " ".join(str(j) for j in range(1, n + 1)))
for i in range(1, n + 1):
    print(f"{i}  " + " ".join(str(G[i][j]) for j in range(1, n + 1)))
print()

x, T, labels, colors, edge_labels, stack, solutions = [], None, {}, [], {}, [], []

def add_node(k, color):
    node = len(T)
    T.add_node(node)
    labels[node] = "(" + ",".join(map(str, x[1:k + 1])) + ")" if k else "start"
    colors.append(color)
    if stack:
        T.add_edge(stack[-1], node)
        edge_labels[(stack[-1], node)] = f"x{k}={x[k]}"
    return node

def NextValue(k):
    while True:
        x[k] = (x[k] + 1) % (m + 1)
        if x[k] == 0:
            return
        for j in range(1, n + 1):
            if G[k][j] and x[k] == x[j]:
                break
        else:
            return
        add_node(k, "lightcoral")

def mColoring(k):
    while True:
        NextValue(k)
        if x[k] == 0:
            return
        if k == n:
            add_node(k, "lightgreen")
            solutions.append(x[1:n + 1])
        else:
            stack.append(add_node(k, "lightblue"))
            mColoring(k + 1)
            stack.pop()

m = 0
while not solutions:
    m += 1
    x, T = [0] * (n + 1), nx.DiGraph()
    labels, colors, edge_labels, stack = {}, [], {}, []
    stack.append(add_node(0, "lightblue"))
    mColoring(1)

print("Chromatic number =", m)
for sol in solutions:
    print("Coloring:", sol)

pos, leaf = {}, [0]

def place(v, depth):
    kids = list(T.successors(v))
    for c in kids:
        place(c, depth + 1)
    if kids:
        pos[v] = (sum(pos[c][0] for c in kids) / len(kids), -depth)
    else:
        pos[v] = (leaf[0] * 2.5, -depth)
        leaf[0] += 1

place(0, 0)
plt.figure(figsize=(max(16, leaf[0] * 1.5), 10))
nx.draw(
    T, pos,
    with_labels=False,
    node_color=colors,
    node_shape="o",
    node_size=250,
    edge_color="gray",
    width=0.8,
    arrows=False
)
nx.draw_networkx_edge_labels(
    T, pos,
    edge_labels=edge_labels,
    font_size=7,
    rotate=False,
    label_pos=0.5
)
plt.title(f"m-Coloring State Space Tree (n={n}, Chromatic Number={m})")
plt.axis("off")
plt.subplots_adjust(left=0.02, right=0.98, top=0.92, bottom=0.05)
plt.show()