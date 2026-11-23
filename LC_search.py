
import heapq

class Node:
    def __init__(self, parent, level, cp, cw, cost, tag, node_id):
        self.parent = parent
        self.level = level
        self.cp = cp
        self.cw = cw
        self.cost = cost
        self.tag = tag
        self.node_id = node_id

    def __lt__(self, other):
        return self.cost < other.cost


def UBound(cp, cw, k, m, w, p):
    b = cp
    c = cw
    for i in range(k, len(w)):
        if c + w[i] <= m:
            c += w[i]
            b -= p[i]
    return b


def Bound(cp, cw, k, m, w, p):
    b = cp
    c = cw
    for i in range(k, len(w)):
        c += w[i]
        if c < m:
            b -= p[i]
        else:
            return b - (1 - (c - m) / w[i]) * p[i]
    return b


def LCSearch(w, p, m):
    n = len(w)
    items = sorted(zip(w, p, range(n)), key=lambda x: x[1] / x[0], reverse=True)
    w_s = [item[0] for item in items]
    p_s = [item[1] for item in items]

    root_cost = Bound(0, 0, 0, m, w_s, p_s)
    upper = UBound(0, 0, 0, m, w_s, p_s)
    E = Node(None, 0, 0, 0, root_cost, 0, 1)

    live_nodes = []
    best_node = None
    total_nodes = 1

    print(f"Node 1 (Root) -> c-cap = {root_cost:.3f}, u-cap = {upper}")

    while True:
        k = E.level
        if k == n:
            if E.cp <= upper:
                upper = E.cp
                best_node = E
                print(f"--> Answer Node Reached at Node {E.node_id} | Optimal Profit = {-upper}")
        else:
            # Left Child (x[k+1] = 1)
            total_nodes += 1
            if E.cw + w_s[k] <= m:
                cp_l = E.cp - p_s[k]
                cw_l = E.cw + w_s[k]
                c_l = Bound(cp_l, cw_l, k + 1, m, w_s, p_s)
                u_l = UBound(cp_l, cw_l, k + 1, m, w_s, p_s)
                if u_l < upper:
                    upper = u_l

                if c_l <= upper:
                    left = Node(E, k + 1, cp_l, cw_l, c_l, 1, total_nodes)
                    heapq.heappush(live_nodes, left)
                    print(f"Node {total_nodes} (x{items[k][2]+1}=1) -> LIVE   | c-cap = {c_l:.3f}, u-cap = {u_l}")
                else:
                    print(f"Node {total_nodes} (x{items[k][2]+1}=1) -> PRUNED | c-cap = {c_l:.3f} > U = {upper}")
            else:
                print(f"Node {total_nodes} (x{items[k][2]+1}=1) -> PRUNED | u-cap = INF (Weight {E.cw + w_s[k]} > {m})")

            # Right Child (x[k+1] = 0)
            total_nodes += 1
            c_r = Bound(E.cp, E.cw, k + 1, m, w_s, p_s)
            u_r = UBound(E.cp, E.cw, k + 1, m, w_s, p_s)
            if u_r < upper:
                upper = u_r

            if c_r <= upper:
                right = Node(E, k + 1, E.cp, E.cw, c_r, 0, total_nodes)
                heapq.heappush(live_nodes, right)
                print(f"Node {total_nodes} (x{items[k][2]+1}=0) -> LIVE   | c-cap = {c_r:.3f}, u-cap = {u_r}")
            else:
                print(f"Node {total_nodes} (x{items[k][2]+1}=0) -> PRUNED | c-cap = {c_r:.3f} > U = {upper}")

        if not live_nodes:
            break

        E = heapq.heappop(live_nodes)
        if E.cost > upper:
            print(f"Node {E.node_id} popped -> PRUNED | c-cap = {E.cost:.3f} > U = {upper}")
            break
        if best_node is not None and E.cost >= upper:
            print(f"Remaining Live Node {E.node_id} (c-cap = {E.cost:.3f}) killed by U = {upper}")
            break

    x = [0] * n
    curr = best_node
    while curr.parent is not None:
        orig_index = items[curr.level - 1][2]
        x[orig_index] = curr.tag
        curr = curr.parent

    print("Final Solution Vector x :", tuple(x))
    print("Maximum Profit          :", -upper)
    print("Total Weight Used       :", best_node.cw, "/", m)
    print("Total Nodes Generated   :", total_nodes)


profit = [44, 41, 37, 9, 31, 18]
weight = [3, 4, 5, 2, 8, 7]
capacity = 15

LCSearch(weight, profit, capacity)


