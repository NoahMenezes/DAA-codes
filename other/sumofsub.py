import networkx as nx
import matplotlib.pyplot as plt

w = sorted(int(t) for t in input("Enter weights: ").split())
m = int(input("Enter target sum m: "))
n = len(w)
w = [0] + w + [float("inf")]
x = [0] * (n + 2)
G = nx.DiGraph()
labels, colors, edge_labels = {}, [], {}
stack = []


def add_node(s, k, r, color, edge=""):
    node = len(G)
    G.add_node(node)
    if color == "lightcoral":
        labels[node] = f"{s}\n{k}\n{r}\nbound"
    elif color == "lightgreen":
        labels[node] = f"{s}\n{k}\n{r}\nsol"
    else:
        labels[node] = f"{s}\n{k}\n{r}"
    colors.append(color)
    if stack:
        G.add_edge(stack[-1], node)
        edge_labels[(stack[-1], node)] = edge
    return node


def SumOfSub(s, k, r):
    x[k] = 1
    if s + w[k] == m:
        add_node(
            s + w[k], k + 1, r - w[k],
            "lightgreen", f"x{k}=1"
        )
        solution = x[1:k + 1] + [0] * (n - k)
        print("\nSubset found:")
        for i in range(n):
            print(f"x{i+1} = {solution[i]}", end=" ")
        print()
    elif s + w[k] + w[k + 1] <= m:
        stack.append(
            add_node(
                s + w[k], k + 1, r - w[k],
                "lightblue", f"x{k}=1"
            )
        )
        SumOfSub(s + w[k], k + 1, r - w[k])
        stack.pop()
    else:
        add_node(
            s + w[k], k + 1, r - w[k],
            "lightcoral", f"x{k}=1"
        )

    if s + r - w[k] >= m and s + w[k + 1] <= m:
        x[k] = 0
        stack.append(
            add_node(
                s, k + 1, r - w[k],
                "lightblue", f"x{k}=0"
            )
        )
        SumOfSub(s, k + 1, r - w[k])
        stack.pop()
    else:
        add_node(
            s, k + 1, r - w[k],
            "lightcoral", f"x{k}=0"
        )


total = sum(w[1:n + 1])
if w[1] > m or total < m:
    print("No solution possible.")
else:
    stack.append(add_node(0, 1, total, "lightblue"))
    SumOfSub(0, 1, total)

    pos, leaf = {}, [0]

    def place(v, depth):
        kids = list(G.successors(v))
        for c in kids:
            place(c, depth + 1)
        if kids:
            pos[v] = (
                sum(pos[c][0] for c in kids) / len(kids),
                -depth * 2
            )
        else:
            pos[v] = (leaf[0] * 3, -depth * 2)
            leaf[0] += 1

    place(0, 0)
    plt.figure(figsize=(max(20, leaf[0] * 2), 12))
    nx.draw(
        G, pos, labels=labels, with_labels=True, node_color="white",
        edgecolors="black", linewidths=1.2, node_shape="s", node_size=1400,
        font_size=7, edge_color="gray", arrows=False
    )
    nx.draw_networkx_edge_labels(
        G, pos, edge_labels=edge_labels, font_size=8,
        rotate=False, bbox=dict(
            facecolor="white", edgecolor="gray", boxstyle="round,pad=0.3"
        )
    )
    plt.title(f"Sum of Subsets w={w[1:n + 1]} m={m}")
    plt.axis("off")
    plt.show()
