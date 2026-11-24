def last_function(P):
    last = {}
    for k, ch in enumerate(P):
        last[ch] = k
    return last


def show_row(P, shift, lo, hi, mismatch_at, cols, width):
    row = ""
    for k, ch in enumerate(P):
        if k == mismatch_at:
            row += f"({ch})"
        elif lo <= k <= hi:
            row += f"[{ch}]"
        else:
            row += f" {ch} "
    line = "   " * shift + row
    print(line.ljust(width) + "|" + cols)


def bm_match(T, P):
    n, m = len(T), len(P)
    last = last_function(P)
    width = 3 * (n + m)
    comparisons = 0

    print("\nBoyer-Moore")
    print("P =", P, "  last =", {c: last[c] for c in sorted(last)})
    print()
    print("".join(f"{k:^3d}" for k in range(n)).ljust(width)
          + "|" + f"{'l':>4}{'j':>5}{'i':>5}")
    print("".join(f" {c} " for c in T).ljust(width) + "|")
    print("-" * (width + 15))

    i = m - 1
    j = m - 1
    i_start = i

    while True:
        comparisons += 1
        if P[j] == T[i]:
            if j == 0:
                show_row(P, i, 0, m - 1, -1,
                         f"{'-':>4}{0:>5}{i_start:>5}   match!", width)
                print(f"\nIndex = {i}")
                print(f"Comparisons = {comparisons}")
                return i
            i -= 1
            j -= 1
        else:
            l = last.get(T[i], -1)
            show_row(P, i - j, j, m - 1, j,
                     f"{l:>4}{j:>5}{i_start:>5}", width)
            i = i + m - min(j, 1 + l)
            j = m - 1
            i_start = i
            if i > n - 1:
                break

    print("\nThere is no substring of T matching P.")
    print(f"Comparisons = {comparisons}")
    return -1


if __name__ == "__main__":
    T = input("Enter text T : ").strip()
    P = input("Enter pattern P : ").strip()

    if not T or not P:
        print("Text and pattern must not be empty.")
    elif len(P) > len(T):
        print("Pattern is longer than the text, so there is no match.")
    else:
        bm_match(T, P)