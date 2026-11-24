import heapq
import matplotlib.pyplot as plt
import networkx as nx

def solve_knapsack_lcbb():
    # Inputs exactly as provided in the image
    w = [2, 4, 3, 5, 8, 7]
    p = [22, 37, 24, 31, 48, 32]
    m = 11
    n = len(w)

    # Graph Setup
    G = nx.DiGraph()
    edge_labels = {}
    node_bounds = {}
    node_counter = [0]
    
    def get_id():
        node_counter[0] += 1
        return node_counter[0]
        
    def fmt(val):
        if val == float('inf'): return "INF"
        return int(val) if val == int(val) else round(val, 2)
        
    def get_bounds(cw, cp, k):
        # Infeasible node
        if cw > m: 
            return float('inf'), float('inf')
        
        # Calculate u (Integer bound) -> Stops packing if item doesn't fit, but checks rest
        c_u = cw; u = cp
        for i in range(k, n):
            if c_u + w[i] <= m:
                c_u += w[i]
                u += p[i]
                
        # Calculate c_hat (Fractional bound) -> Takes fraction of first item that doesn't fit
        c_f = cw; c_hat = cp
        for i in range(k, n):
            if c_f + w[i] <= m:
                c_f += w[i]
                c_hat += p[i]
            else:
                c_hat += p[i] * ((m - c_f) / w[i])
                break
                
        return -c_hat, -u

    global_U = float('inf')
    pq = []
    best_path = None
    
    # Generate Root Node (Node 1)
    r_c_hat, r_u = get_bounds(0, 0, 0)
    root_id = get_id()
    global_U = min(global_U, r_u)
    
    G.add_node(root_id, type='normal')
    node_bounds[root_id] = f"{fmt(r_c_hat)}\n{fmt(r_u)}"
    # Priority Queue stores: (c_hat, node_id, level, current_profit, current_weight, path_vector)
    heapq.heappush(pq, (r_c_hat, root_id, 0, 0, 0, []))
    
    # LC Search Loop
    while pq:
        c_hat, c_id, k, cp, cw, path = heapq.heappop(pq)
        
        # Solution leaf found
        if k == n:
            if c_hat == global_U and best_path is None:
                best_path = path
                G.nodes[c_id]['type'] = 'solution'
            continue
            
        # Left Child (x_k = 1)
        cw_left, cp_left = cw + w[k], cp + p[k]
        path_left = path + [1]
        l_c_hat, l_u = get_bounds(cw_left, cp_left, k + 1)
        l_id = get_id()
        G.add_edge(c_id, l_id)
        edge_labels[(c_id, l_id)] = f"x_{k+1}=1"
        
        if l_c_hat == float('inf'):
            G.nodes[l_id]['type'] = 'inf'
            node_bounds[l_id] = "INF"
        else:
            global_U = min(global_U, l_u)
            if l_c_hat > global_U:
                G.nodes[l_id]['type'] = 'killed'
                node_bounds[l_id] = f"{fmt(l_c_hat)}\n{fmt(l_u)}\nKill"
            else:
                G.nodes[l_id]['type'] = 'normal'
                node_bounds[l_id] = f"{fmt(l_c_hat)}\n{fmt(l_u)}"
                heapq.heappush(pq, (l_c_hat, l_id, k + 1, cp_left, cw_left, path_left))
                
        # Right Child (x_k = 0)
        cw_right, cp_right = cw, cp
        path_right = path + [0]
        r_c_hat, r_u = get_bounds(cw_right, cp_right, k + 1)
        r_id = get_id()
        G.add_edge(c_id, r_id)
        edge_labels[(c_id, r_id)] = f"x_{k+1}=0"
        
        if r_c_hat == float('inf'):
            G.nodes[r_id]['type'] = 'inf'
            node_bounds[r_id] = "INF"
        else:
            global_U = min(global_U, r_u)
            if r_c_hat > global_U:
                G.nodes[r_id]['type'] = 'killed'
                node_bounds[r_id] = f"{fmt(r_c_hat)}\n{fmt(r_u)}\nKill"
            else:
                G.nodes[r_id]['type'] = 'normal'
                node_bounds[r_id] = f"{fmt(r_c_hat)}\n{fmt(r_u)}"
                heapq.heappush(pq, (r_c_hat, r_id, k + 1, cp_right, cw_right, path_right))

    # --- Terminal Output ---
    final_weight = sum(w[i] for i in range(n) if best_path[i] == 1)
    final_profit = sum(p[i] for i in range(n) if best_path[i] == 1)
    
    # Format the solution vector as x1 = 1, x2 = 0, etc.
    sol_vector_str = ", ".join(f"x{i+1} = {val}" for i, val in enumerate(best_path))
    
    print(f"Solution vector: {sol_vector_str}")
    print(f"Total weight \nW = {'+'.join([str(w[i]) for i in range(n) if best_path[i] == 1])} = {final_weight}")
    print(f"Total profit / Maximum profit \nP = {'+'.join([str(p[i]) for i in range(n) if best_path[i] == 1])} = {final_profit}")

    # --- Matplotlib Tree Visualization ---
    pos = {}
    def assign_pos(node, x_c, y_c, x_off):
        pos[node] = (x_c, y_c)
        ch = sorted(list(G.successors(node)), key=lambda c: edge_labels[(node, c)], reverse=True)
        if len(ch) == 1: 
            assign_pos(ch[0], x_c, y_c - 1, x_off / 1.5)
        elif len(ch) >= 2:
            assign_pos(ch[0], x_c - x_off, y_c - 1, x_off / 1.8)
            assign_pos(ch[1], x_c + x_off, y_c - 1, x_off / 1.8)
            
    assign_pos(1, 0, 0, 8)
    
    plt.figure(figsize=(16, 12))
    nx.draw_networkx_edges(G, pos, arrows=False, edge_color='gray')
    nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels, font_size=9, bbox=dict(alpha=0, edgecolor='none'))
    
    # Draw Nodes with IDs
    nx.draw_networkx_nodes(G, pos, node_size=700, node_color='white', edgecolors='black')
    nx.draw_networkx_labels(G, pos, font_size=11, font_weight="bold")
    
    # Draw Bound texts (c_hat and u) offset outside to the top-right of each node (matching notes)
    pos_bounds = {node: (coords[0] + 0.5, coords[1] + 0.3) for node, coords in pos.items()}
    nx.draw_networkx_labels(G, pos_bounds, labels=node_bounds, font_size=9, font_color="darkred")

    plt.title("0/1 Knapsack - LC Branch & Bound State Space Tree", fontsize=16, pad=20)
    plt.axis('off')
    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    solve_knapsack_lcbb()