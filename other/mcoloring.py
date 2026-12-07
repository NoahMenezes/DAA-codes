import networkx as nx
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D

G = [
    [0, 1, 1, 1, 0, 0],
    [1, 0, 0, 1, 0, 0],
    [1, 0, 0, 0, 1, 0],
    [1, 1, 0, 0, 1, 1],
    [0, 0, 1, 1, 0, 1],
    [0, 0, 0, 1, 1, 0],
]
n = len(G)
G = [[0] * (n + 1)] + [[0] + row for row in G]

print("\nAdjacency Matrix:")
for i in range(1, n + 1):
    print(*G[i][1:n + 1])

if any(G[i][i] for i in range(1, n + 1)):
    print("No coloring possible (graph contains a self-loop).")
    raise SystemExit(1)

x, T, kinds, edge_labels, stack, solutions = [], None, {}, {}, [], []


def add_node(k, kind):
    """Create a state-space-tree node. Node numbers follow DFS order, starting at 1."""
    node = len(T) + 1
    T.add_node(node)
    kinds[node] = kind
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
        add_node(k, "killed")


def mColoring(k):
    while True:
        NextValue(k)
        if x[k] == 0:
            return
        if k == n:
            add_node(k, "solution")
            solutions.append(x[1:n + 1])
        else:
            stack.append(add_node(k, "normal"))
            mColoring(k + 1)
            stack.pop()


m = 0
while not solutions:
    m += 1
    x, T = [0] * (n + 1), nx.DiGraph()
    kinds, edge_labels, stack = {}, {}, []
    stack.append(add_node(0, "normal"))
    mColoring(1)

print("Chromatic number =", m)
sol_strings = []
for i, sol in enumerate(solutions, 1):
    s = ", ".join(f"x{j}={c}" for j, c in enumerate(sol, 1))
    sol_strings.append(f"Solution {i}: {s}")
    print(sol_strings[-1])

pos, leaf = {}, [0]
max_depth = [0]


def place(v, depth):
    max_depth[0] = max(max_depth[0], depth)
    kids = list(T.successors(v))
    for c in kids:
        place(c, depth + 1)
    if kids:
        pos[v] = (
            sum(pos[c][0] for c in kids) / len(kids),
            -depth * 4
        )
    else:
        pos[v] = (leaf[0] * 6, -depth * 4)
        leaf[0] += 1


place(1, 0)

normal = [v for v in T if kinds[v] == "normal"]
killed = [v for v in T if kinds[v] == "killed"]
solved = [v for v in T if kinds[v] == "solution"]

fig = plt.figure(
    figsize=(
        max(24, leaf[0] * 3), max(12, max_depth[0] * 2)
    )
)

nx.draw_networkx_edges(
    T, pos,
    arrows=False, edge_color="gray", width=0.8
)

SIZE = 500

nx.draw_networkx_nodes(
    T, pos, nodelist=normal, node_shape="o", node_size=SIZE,
    node_color="white", edgecolors="black", linewidths=1
)

nx.draw_networkx_nodes(
    T, pos,
    nodelist=killed, node_shape="o", node_size=SIZE,
    node_color="darkgray", edgecolors="black", linewidths=1
)

nx.draw_networkx_nodes(
    T, pos,
    nodelist=solved, node_shape="o", node_size=SIZE,
    node_color="white", edgecolors="black", linewidths=3.5
)

nx.draw_networkx_labels(
    T, pos,
    labels={v: str(v) for v in T}, font_size=7
)

nx.draw_networkx_edge_labels(
    T, pos, edge_labels=edge_labels, font_size=8,
    rotate=False,
    label_pos=0.5, bbox=dict(
        facecolor="white", edgecolor="gray", boxstyle="round,pad=0.2"
    )
)

plt.title(f"m-Coloring State Space Tree (n={n}, Chromatic Number={m})")
plt.axis("off")

legend = [
    Line2D(
        [0], [0],
        marker="o", color="w",
        markerfacecolor="white", markeredgecolor="black", markersize=11,
        label="Live node"
    ),
    Line2D(
        [0], [0],
        marker="o", color="w",
        markerfacecolor="darkgray", markeredgecolor="black", markersize=11,
        label="Removed (bounded) node"
    ),
    Line2D(
        [0], [0],
        marker="o", color="w",
        markerfacecolor="white", markeredgecolor="black", markeredgewidth=3,
        markersize=11, label="Solution node"
    )
]
plt.legend(handles=legend, loc="upper right")

rows = [
    "    ".join(sol_strings[i:i + 3])
    for i in range(0, len(sol_strings), 3)
]

text = "Solutions (x1..xn = colour of each vertex):\n" + "\n".join(rows)
bottom = min(0.35, 0.06 + 0.03 * (len(rows) + 1))
plt.figtext(
    0.02, 0.01,
    text, ha="left", va="bottom", fontsize=9,
    family="monospace"
)

plt.subplots_adjust(
    left=0.02, right=0.98, top=0.92, bottom=bottom
)

plt.show()
