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
    labels[node] = f"s={s}\nk={k}\nr={r}"
    colors.append(color)
    if stack:
        G.add_edge(stack[-1], node)
        edge_labels[(stack[-1], node)] = edge
    return node
def SumOfSub(s, k, r):
    x[k] = 1
    if s + w[k] == m:                                       
        add_node(s + w[k], k + 1, r - w[k], "lightgreen", f"x{k}=1")
        print("Subset found:", x[1:k + 1] + [0] * (n - k))
    elif s + w[k] + w[k + 1] <= m:
        stack.append(add_node(s + w[k], k + 1, r - w[k], "lightblue", f"x{k}=1"))
        SumOfSub(s + w[k], k + 1, r - w[k])
        stack.pop()
    else:                                                   
        add_node(s + w[k], k + 1, r - w[k], "lightcoral", f"x{k}=1")
    if s + r - w[k] >= m and s + w[k + 1] <= m:
        x[k] = 0
        stack.append(add_node(s, k + 1, r - w[k], "lightblue", f"x{k}=0"))
        SumOfSub(s, k + 1, r - w[k])
        stack.pop()
    else:                                                   
        add_node(s, k + 1, r - w[k], "lightcoral", f"x{k}=0")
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
            pos[v] = (sum(pos[c][0] for c in kids) / len(kids), -depth)
        else:
            pos[v] = (leaf[0], -depth)
            leaf[0] += 1
    place(0, 0)
    plt.figure(figsize=(16, 8))
    nx.draw(G, pos, labels=labels, node_color=colors, node_shape="s",
            node_size=1800, font_size=7, edge_color="gray", arrows=False)
    nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels, font_size=7)
    plt.title(f"Sum of Subsets  w={w[1:n + 1]}  m={m}")
    plt.show()