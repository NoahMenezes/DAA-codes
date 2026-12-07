import heapq
import textwrap
import networkx as nx
import matplotlib.pyplot as plt


class Node:
    def __init__(self, char=None, freq=0, left=None, right=None, name=None):
        self.char = char
        self.freq = freq
        self.left = left
        self.right = right
        self.name = name

    def disp(self):
        if self.char is not None:
            return "sp" if self.char == " " else self.char
        return self.name


def print_freq_rows(title, pairs, per_row=14):
    print(f"\n{title}:")
    for i in range(0, len(pairs), per_row):
        chunk = pairs[i:i + per_row]
        print("  Char : " + " ".join(f"{('sp' if c == ' ' else c):>2}" for c, _ in chunk))
        print("  Freq : " + " ".join(f"{f:>2}" for _, f in chunk))


def huffman(text):
    freq_map = {}
    for ch in text:
        freq_map[ch] = freq_map.get(ch, 0) + 1

    print_freq_rows("Character Frequencies (order of appearance)", list(freq_map.items()))
    sorted_pairs = sorted(freq_map.items(), key=lambda kv: kv[1])
    print_freq_rows("Sorted Frequencies (ascending)", sorted_pairs)

    Q = []
    order = 0
    for ch, f in freq_map.items():
        T = Node(char=ch, freq=f)
        heapq.heappush(Q, (f, order, T))
        order += 1

    if len(Q) == 1:
        f1, _, T1 = heapq.heappop(Q)
        root = Node(freq=f1, left=T1, name="r1")
        return root, freq_map, [root]

    print("\nHuffman Tree Merge Steps:")
    trees = []
    r = 1
    while len(Q) > 1:
        f1, _, T1 = heapq.heappop(Q)
        f2, _, T2 = heapq.heappop(Q)
        rname = f"r{r}"
        T = Node(freq=f1 + f2, left=T1, right=T2, name=rname)
        heapq.heappush(Q, (f1 + f2, order, T))
        order += 1
        trees.append(T)
        print(f"  {rname:<3}: {T1.disp()}({f1}) + {T2.disp()}({f2}) -> {rname}({f1 + f2})")
        r += 1

    _, _, root = heapq.heappop(Q)
    return root, freq_map, trees


def build_codes(node, prefix="", codes=None):
    if codes is None:
        codes = {}
    if node.char is not None:
        codes[node.char] = prefix or "0"
    else:
        if node.left:
            build_codes(node.left, prefix + "0", codes)
        if node.right:
            build_codes(node.right, prefix + "1", codes)
    return codes


def decode_bits(bits, root):
    out = []
    cur = root
    for b in bits:
        cur = cur.left if b == "0" else cur.right
        if cur.char is not None:
            out.append(cur.char)
            cur = root
    return "".join(out)


def draw_subtree(ax, root, show_bits=False, fsize=8, pad=0.28):
    G = nx.DiGraph()
    pos, edge_labels, leaf_x = {}, {}, [0]
    nid = [0]

    def build(node, depth):
        cur = nid[0]
        nid[0] += 1
        is_leaf = node.char is not None
        lbl = ("sp" if node.char == " " else node.char) if is_leaf else str(node.freq)
        G.add_node(cur, leaf=is_leaf, label=lbl)

        if is_leaf:
            pos[cur] = (leaf_x[0] * 1.4, -depth)
            leaf_x[0] += 1
        else:
            kids = []
            if node.left:
                lc = build(node.left, depth + 1)
                G.add_edge(cur, lc)
                edge_labels[(cur, lc)] = "0"
                kids.append(lc)
            if node.right:
                rc = build(node.right, depth + 1)
                G.add_edge(cur, rc)
                edge_labels[(cur, rc)] = "1"
                kids.append(rc)
            pos[cur] = (sum(pos[c][0] for c in kids) / len(kids), -depth)
        return cur

    build(root, 0)
    nx.draw_networkx_edges(G, pos, ax=ax, arrows=False, edge_color="gray", width=1.0)
    if show_bits:
        nx.draw_networkx_edge_labels(
            G,
            pos,
            edge_labels=edge_labels,
            ax=ax,
            font_size=fsize,
            rotate=False,
            bbox=dict(alpha=0, edgecolor="none"),
        )

    for is_leaf, box, fc in [
        (False, f"circle, pad={pad}", "#e6f2ff"),
        (True, f"square, pad={pad}", "white"),
    ]:
        lbls = {u: d["label"] for u, d in G.nodes(data=True) if d["leaf"] == is_leaf}
        if lbls:
            nx.draw_networkx_labels(
                G,
                pos,
                labels=lbls,
                ax=ax,
                font_size=fsize,
                font_weight="bold",
                bbox=dict(facecolor=fc, edgecolor="black", boxstyle=box),
            )

    xs = [p[0] for p in pos.values()]
    ys = [p[1] for p in pos.values()]
    ax.set_xlim(min(xs) - 1.1, max(xs) + 1.1)
    ax.set_ylim(min(ys) - 0.8, max(ys) + 0.8)
    ax.set_title(f"{root.name} (sum={root.freq})", fontsize=fsize + 2, pad=4)
    ax.axis("off")


def plot_all_trees(trees):
    intermediate = trees[:-1]
    batch_size = 8
    for start in range(0, len(intermediate), batch_size):
        chunk = intermediate[start:start + batch_size]
        cols = min(4, len(chunk)) if len(chunk) <= 4 or max(t.freq for t in chunk) <= 20 else 2
        rows = (len(chunk) + cols - 1) // cols
        fig, axes = plt.subplots(rows, cols, figsize=(15, 3.6 * rows))
        axes_flat = [axes] if rows * cols == 1 else list(axes.flat)
        for ax, tree in zip(axes_flat, chunk):
            draw_subtree(ax, tree, show_bits=False, fsize=7.5, pad=0.25)
        for ax in axes_flat[len(chunk):]:
            ax.axis("off")
        fig.suptitle(f"Huffman Subtrees ({chunk[0].name} - {chunk[-1].name})", fontsize=13)
        plt.tight_layout()
        plt.show()

    final = trees[-1]
    fig, ax = plt.subplots(figsize=(16, 8.5))
    draw_subtree(ax, final, show_bits=True, fsize=8.5, pad=0.3)
    ax.set_title(f"Final Huffman Coding Tree {final.name} (Total = {final.freq})", fontsize=14, pad=10)
    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    X = input("Enter string (X): ")
    if not X:
        print("Input string must not be empty.")
    else:
        root, freq_map, trees = huffman(X)
        codes = build_codes(root)
        print("\nHuffman Codes:")
        ordered = sorted(codes, key=lambda c: (codes[c], c))
        half = (len(ordered) + 1) // 2
        for idx in range(half):
            c1 = ordered[idx]
            s1 = f"{('sp' if c1 == ' ' else c1):>2} = {codes[c1]:<8}"
            if idx + half < len(ordered):
                c2 = ordered[idx + half]
                s2 = f"{('sp' if c2 == ' ' else c2):>2} = {codes[c2]}"
                print(f"  {s1}  {s2}")
            else:
                print(f"  {s1}")

        encoded = "".join(codes[ch] for ch in X)
        decoded = decode_bits(encoded, root)
        total_bits = len(encoded)
        ascii_bits = 8 * len(X)
        saved = (1 - total_bits / ascii_bits) * 100

        print("\nEncoded bitstring:")
        for line in textwrap.wrap(encoded, 74):
            print("  " + line)
        print(f"Decoded matches input: {decoded == X}")
        print(f"Total ASCII bits : {ascii_bits} bits (8 bits/char)")
        print(f"Huffman bits     : {total_bits} bits (saved {saved:.2f}%)")
        plot_all_trees(trees)
        