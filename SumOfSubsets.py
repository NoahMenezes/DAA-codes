import matplotlib.pyplot as plt
import networkx as nx

def solve_sum_of_subsets():
    w, m, n = [55, 110, 165, 220, 275], 330, 5
    x, G, edge_labels, nc = [0] * n, nx.DiGraph(), {}, [0]
    
    def get_id(): nc[0] += 1; return nc[0]
        
    def sum_of_sub(s, k, r, p_id, elabel):
        c_id = get_id()
        G.add_node(c_id, type='state', label=f"[{s},{k+1},{r}]")
        if p_id: 
            G.add_edge(p_id, c_id); edge_labels[(p_id, c_id)] = elabel
            
        sol_left = False
        x[k] = 1
        if s + w[k] == m:
            print(f"Solution Vector: {x[:k+1] + [0]*(n-k-1)}")
            s_id = get_id()
            G.add_node(s_id, type='answer', label="A")
            G.add_edge(c_id, s_id); edge_labels[(c_id, s_id)] = f"x_{k+1}=1"
            sol_left = True  
        elif k + 1 < n:
            if s + w[k] + w[k+1] <= m:
                sum_of_sub(s + w[k], k + 1, r - w[k], c_id, f"x_{k+1}=1")
            else:
                b_id = get_id()
                G.add_node(b_id, type='bound', label=f"B\n[{s+w[k]},{k+2},{r-w[k]}]")
                G.add_edge(c_id, b_id); edge_labels[(c_id, b_id)] = f"x_{k+1}=1"
            
        x[k] = 0
        if k + 1 < n:
            if (s + r - w[k] >= m) and (s + w[k+1] <= m):
                sum_of_sub(s, k + 1, r - w[k], c_id, f"x_{k+1}=0")
            elif not sol_left:  
                b_id = get_id()
                G.add_node(b_id, type='bound', label=f"B\n[{s},{k+2},{r-w[k]}]")
                G.add_edge(c_id, b_id); edge_labels[(c_id, b_id)] = f"x_{k+1}=0"

    print("Output: ")
    sum_of_sub(0, 0, sum(w), None, "")
    
    pos = {}
    def assign_pos(node, x_c, y_c, x_off):
        pos[node] = (x_c, y_c)
        ch = sorted(list(G.successors(node)), key=lambda c: edge_labels[(node, c)], reverse=True)
        if len(ch) == 1: assign_pos(ch[0], x_c, y_c - 1, x_off / 1.5)
        elif len(ch) >= 2:
            assign_pos(ch[0], x_c - x_off, y_c - 1, x_off / 1.8)
            assign_pos(ch[1], x_c + x_off, y_c - 1, x_off / 1.8)
            
    assign_pos(1, 0, 0, 5)
    plt.figure(figsize=(14, 8))
    nx.draw_networkx_edges(G, pos, arrows=False, edge_color='gray')
    nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels, font_size=9, bbox=dict(alpha=0, edgecolor='none'))
    
    def draw(ntype, fc, ec, shape, fsize):
        lbls = {n: G.nodes[n]['label'] for n in G.nodes if G.nodes[n]['type'] == ntype}
        if lbls: nx.draw_networkx_labels(G, pos, labels=lbls, font_size=fsize, font_weight="bold",
                                         bbox=dict(facecolor=fc, edgecolor=ec, boxstyle=f'{shape},pad=0.3'))
                                         
    draw('state', 'white', 'black', 'square', 10)
    draw('answer', 'white', 'black', 'circle', 12)
    draw('bound', '#ffe6e6', 'red', 'square', 9)
    
    plt.title("Sum of Subsets - State Space Tree", fontsize=15, pad=10)
    plt.axis('off'); plt.tight_layout(); plt.show()

if __name__ == "__main__":
    solve_sum_of_subsets()