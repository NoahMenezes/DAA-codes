import heapq
import networkx as nx
import matplotlib.pyplot as plt


def compute_bounds(cur_p, cur_w, idx, n, p, w, m):
    """
    Returns (c_hat, upper_bound) in minimization form (negative profit).
    c_hat = fractional upper bound (negated)
    upper_bound = integer feasible bound (negated)
    """
    if cur_w > m:
        return float("inf"), float("inf")

    rem = m - cur_w
    profit_sum = cur_p
    j = idx

    while j < n and w[j] <= rem:
        rem -= w[j]
        profit_sum += p[j]
        j += 1

    # Integer feasible bound from taking all whole items that fit
    u_bound = -profit_sum

    # Fractional bound (c_hat)
    c_hat = -profit_sum
    if j < n and rem > 0:
        c_hat -= rem * (p[j] / w[j])

    return c_hat, u_bound


def solve_knapsack_lcbb(p, w, m):
    n = len(p)
    T = nx.DiGraph()
    edge_labels = {}
    node_info = {}

    node_id = 0

    def add_node(parent, edge_lbl, x_vec, cur_p, cur_w, c_hat, u_val, state):
        nonlocal node_id
        node_id += 1
        nid = node_id
        T.add_node(nid)
        if parent is not None:
            T.add_edge(parent, nid)
            edge_labels[(parent, nid)] = edge_lbl
        node_info[nid] = {
            "x": list(x_vec),
            "p": cur_p,
            "w": cur_w,
            "c_hat": c_hat,
            "u": u_val,
            "state": state,  # "active", "bounded", "solution"
        }
        return nid

    root_x = [0] * n
    c_root, u_root = compute_bounds(0, 0, 0, n, p, w, m)
    root_id = add_node(None, "", root_x, 0, 0, c_root, u_root, "active")

    # Best integer solution found so far
    best_profit = 0
    best_x = [0] * n
    best_nid = None
    upper = u_root if u_root != float("inf") else 0

    # Min-heap keyed by c_hat: (c_hat, nid, idx, cur_p, cur_w, x_vec)
    pq = []
    heapq.heappush(pq, (c_root, root_id, 0, 0, 0, root_x))

    while pq:
        c_val, nid, idx, cur_p, cur_w, x_vec = heapq.heappop(pq)

        if node_info[nid]["state"] == "bounded":
            continue

        # If this node's lower/fractional bound is worse than current best integer bound, prune it
        if c_val > upper:
            node_info[nid]["state"] = "bounded"
            continue

        # If all items decided or no items left
        if idx == n:
            if cur_w <= m and cur_p >= best_profit:
                best_profit = cur_p
                best_x = list(x_vec)
                best_nid = nid
            upper = min(upper, -cur_p)
            continue

        # Branch 1: Include item idx (x[idx] = 1)
        inc_w = cur_w + w[idx]
        inc_p = cur_p + p[idx]
        inc_x = list(x_vec)
        inc_x[idx] = 1

        if inc_w > m:
            # Show infeasible/over-capacity child as bounded (red)
            add_node(nid, f"x{idx+1}=1", inc_x, inc_p, inc_w, float("inf"), float("inf"), "bounded")
        else:
            c_inc, u_inc = compute_bounds(inc_p, inc_w, idx + 1, n, p, w, m)
            if u_inc < upper:
                upper = u_inc
            if inc_p > best_profit:
                best_profit = inc_p
                best_x = list(inc_x)
            inc_state = "bounded" if c_inc > upper else "active"
            inc_id = add_node(nid, f"x{idx+1}=1", inc_x, inc_p, inc_w, c_inc, u_inc, inc_state)
            if inc_state == "active":
                heapq.heappush(pq, (c_inc, inc_id, idx + 1, inc_p, inc_w, inc_x))

        # Branch 2: Exclude item idx (x[idx] = 0)
        exc_x = list(x_vec)
        exc_x[idx] = 0
        c_exc, u_exc = compute_bounds(cur_p, cur_w, idx + 1, n, p, w, m)
        if u_exc < upper:
            upper = u_exc
        exc_state = "bounded" if c_exc > upper else "active"
        exc_id = add_node(nid, f"x{idx+1}=0", exc_x, cur_p, cur_w, c_exc, u_exc, exc_state)
        if exc_state == "active":
            heapq.heappush(pq, (c_exc, exc_id, idx + 1, cur_p, cur_w, exc_x))

    # If a complete leaf wasn't reached with best_profit, match the node that achieved best_profit
    if best_nid is None:
        for nid, info in node_info.items():
            if info["p"] == best_profit and info["w"] <= m and info["state"] != "bounded":
                best_nid = nid
                break

    # Mark any node with c_hat > best integer profit (-best_profit) as bounded for visual clarity
    for nid, info in node_info.items():
        if info["state"] != "bounded" and info["c_hat"] > -best_profit:
            info["state"] = "bounded"

    node_colors = []
    for nid in T.nodes():
        if nid == best_nid:
            node_colors.append("lightgreen")
        elif node_info[nid]["state"] == "bounded":
            node_colors.append("lightcoral")
        else:
            node_colors.append("lightblue")

    return T, edge_labels, node_info, node_colors, best_profit, best_x


def fmt_num(val):
    if val == float("inf"):
        return "∞"
    if abs(val - round(val)) < 1e-9:
        return str(int(round(val)))
    return f"{val:.3f}".rstrip("0").rstrip(".")


def plot_tree(T, edge_labels, node_info, node_colors, title):
    pos = {}
    leaf_x = [0]

    def place(v, depth):
        kids = list(T.successors(v))
        for c in kids:
            place(c, depth + 1)
        if kids:
            pos[v] = (sum(pos[c][0] for c in kids) / len(kids), -depth * 2.4)
        else:
            pos[v] = (leaf_x[0] * 3.6, -depth * 2.4)
            leaf_x[0] += 1

    place(1, 0)

    plt.figure(figsize=(max(16, leaf_x[0] * 2.2), 11))
    nx.draw(
        T,
        pos,
        labels={n: str(n) for n in T.nodes()},
        with_labels=True,
        node_color=node_colors,
        node_size=650,
        font_size=9,
        font_weight="bold",
        edge_color="gray",
        width=1.1,
        arrows=False,
    )

    for nid, (x_pos, y_pos) in pos.items():
        info = node_info[nid]
        plt.text(
            x_pos + 0.25,
            y_pos + 0.15,
            f"ĉ={fmt_num(info['c_hat'])}\nu={fmt_num(info['u'])}",
            fontsize=7.5,
            bbox=dict(boxstyle="round,pad=0.2", facecolor="white", edgecolor="lightgray", alpha=0.9),
        )

    nx.draw_networkx_edge_labels(
        T,
        pos,
        edge_labels=edge_labels,
        font_size=8,
        font_weight="bold",
        rotate=False,
        label_pos=0.5,
    )

    plt.title(title)
    plt.axis("off")
    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    n = int(input("Number of items: "))
    profits = list(map(int, input("Enter profits: ").replace(",", " ").split()))
    weights = list(map(int, input("Enter weights: ").replace(",", " ").split()))
    capacity = int(input("Enter knapsack capacity: "))

    T, e_labels, n_info, n_colors, max_p, sol_vec = solve_knapsack_lcbb(profits, weights, capacity)
    total_w = sum(wi * xi for wi, xi in zip(weights, sol_vec))

    print("\nTotal nodes generated:", len(T.nodes()))
    print("Solution vector:", "".join(map(str, sol_vec)), sol_vec)
    print("Total weight:", total_w, "/", capacity)
    print("Maximum profit:", max_p)

    plot_tree(
        T,
        e_labels,
        n_info,
        n_colors,
        f"0/1 Knapsack LC Branch & Bound (Nodes={len(T.nodes())}, Profit={max_p}, x={''.join(map(str, sol_vec))})",
    )