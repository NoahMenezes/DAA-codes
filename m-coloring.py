import matplotlib.pyplot as plt
import matplotlib.patches as patches

G = [
    [0, 1, 1, 1, 0, 0],
    [1, 0, 0, 1, 0, 0],
    [1, 0, 0, 0, 1, 0],
    [1, 1, 0, 0, 1, 1],
    [0, 0, 1, 1, 0, 1],
    [0, 0, 0, 1, 1, 0],
]
COLORS = {1: ("Blue", "#4A90E2"), 2: ("Yellow", "#F5D76E"), 3: ("Green", "#58D68D"), 4: ("Red", "#EC7063")}
n = len(G)


def is_safe(k, c, x):
    return all(not (G[k][j] and x[j] == c) for j in range(k))


def chromatic_number():
    def can_color(k, m, x):
        if k == n:
            return True
        for c in range(1, m + 1):
            if is_safe(k, c, x):
                x[k] = c
                if can_color(k + 1, m, x):
                    return True
                x[k] = 0
        return False

    return next(m for m in range(1, n + 1) if can_color(0, m, [0] * n))


def solve_graph_coloring():
    m, x, solutions = chromatic_number(), [0] * n, []
    nodes = {1: (0, True)}       
    children = {1: []}          
    edges = []                   

    def backtrack(k, parent):
        for c in range(1, m + 1):
            x[k] = c
            cid = len(nodes) + 1
            valid = is_safe(k, c, x)
            nodes[cid] = (c, valid)
            children[cid] = []
            children[parent].append(cid)
            edges.append((parent, cid, f"x{k + 1}={c}", c))

            if valid:
                if k == n - 1:
                    solutions.append(x.copy())
                else:
                    backtrack(k + 1, cid)
        x[k] = 0

    backtrack(0, 1)

    print("Graph Coloring (Backtracking): ")
    for i, sol in enumerate(solutions, 1):
        print(f"Coloring Vector {i:2d}: " + ", ".join(f"x{j + 1} = {v}" for j, v in enumerate(sol)))
    print(f"\nTotal Solutions: {len(solutions)}\nChromatic Number: {m}\nNo. of nodes in the tree: {len(nodes)}")

    pos, leaf_x, r, x_step, y_step = {}, [0.0], 4.2, 10.2, 34.0

    def layout(u, depth):
        if not children[u]:
            pos[u] = (leaf_x[0], -depth * y_step)
            leaf_x[0] += x_step
        else:
            for v in children[u]:
                layout(v, depth + 1)
            pos[u] = (sum(pos[v][0] for v in children[u]) / len(children[u]), -depth * y_step)

    layout(1, 0)
    fig, ax = plt.subplots(figsize=(75, 28))

    for u, v, lbl, c in edges:
        x1, y1, x2, y2 = *pos[u], *pos[v]
        ax.plot([x1, x2], [y1, y2], "k-", lw=1.4, zorder=1)
        f = 0.42 + 0.14 * (c - 1)
        ax.text(x1 + f * (x2 - x1), y1 + f * (y2 - y1), lbl, fontsize=12.5, fontweight="bold",
                ha="center", va="center", bbox=dict(fc="white", ec="none", pad=0.8), zorder=2)

    for u, (c, valid) in nodes.items():
        cx, cy = pos[u]
        if u == 1:
            ax.add_patch(patches.Circle((cx, cy), r * 1.15, fc="white", ec="black", lw=2.6, zorder=3))
            ax.text(cx, cy + r * 1.15 + 1.8, "1", fontsize=20, fontweight="bold", ha="center", va="bottom", zorder=4)
        else:
            fc, hatch = (COLORS[c][1], None) if valid else ("#D5D8DC", "////")
            ax.add_patch(patches.Circle((cx, cy), r, fc=fc, ec="black", hatch=hatch, lw=1.8, zorder=3))
            if not children[u]:
                ax.text(cx, cy - r - 1.8, str(u), fontsize=15, fontweight="bold", ha="center", va="top", zorder=4)
            else:
                ax.text(cx + r + 1.0, cy + r * 0.4, str(u), fontsize=16, fontweight="bold",
                        ha="left", va="bottom", bbox=dict(fc="white", ec="none", alpha=0.85, pad=0.4), zorder=4)

    handles = [patches.Patch(fc=COLORS[i][1], ec="black", label=f"{i}: {COLORS[i][0]}") for i in range(1, m + 1)]
    handles.append(patches.Patch(fc="#D5D8DC", ec="black", hatch="////", label="Invalid (Pruned)"))
    ax.legend(handles=handles, loc="lower center", bbox_to_anchor=(0.5, 1.01), ncol=m + 1, fontsize=20, frameon=True)
    ax.set_title("Graph Coloring - Full Backtracking State Space Tree (18 Solutions)", fontsize=30, fontweight="bold", pad=65)
    ax.set_aspect("equal")
    ax.autoscale_view()
    ax.axis("off")
    plt.tight_layout()
    plt.savefig("graph_coloring_tree.svg", format="svg", bbox_inches="tight")
    print("\nSaved 'graph_coloring_tree.svg'")
    plt.show()

if __name__ == "__main__":
    solve_graph_coloring()