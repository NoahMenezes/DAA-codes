def kmp_failure_function(P):
    m = len(P)
    f = [0] * m
    i, j = 1, 0
    while i < m:
        if P[j] == P[i]:
            f[i] = j + 1
            i += 1
            j += 1
        elif j > 0:
            j = f[j - 1]
        else:
            f[i] = 0
            i += 1
    return f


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


def kmp_match(T, P):
    n, m = len(T), len(P)
    f = kmp_failure_function(P)
    width = 3 * (n + m)
    comparisons = 0

    print("\nKMP")
    print("P =", P, "  f =", f)
    print()
    print("".join(f"{k:^3d}" for k in range(n)).ljust(width)
          + "|" + f"{'i':>4}{'j':>5}")
    print("".join(f" {c} " for c in T).ljust(width) + "|")
    print("-" * (width + 25))

    i = 0
    j = 0
    run_start_j = 0
    while i < n:
        comparisons += 1
        if P[j] == T[i]:
            if j == m - 1:
                show_row(P, i - m + 1, run_start_j, m - 1, -1,
                         f"{i:>4}{j:>5}   match, start = {i}-{m - 1} = {i - m + 1}",
                         width)
                print(f"\nIndex = {i - m + 1}")
                print(f"Comparisons = {comparisons}")
                return i - m + 1
            i += 1
            j += 1
        elif j > 0:
            new_j = f[j - 1]
            show_row(P, i - j, run_start_j, j, j,
                     f"{i:>4}{new_j:>5}   j = f({j - 1}) = {new_j}", width)
            j = new_j
            run_start_j = j
        else:
            show_row(P, i, 0, 0, 0, f"{i + 1:>4}{0:>5}", width)
            i += 1
            run_start_j = 0

    print("\nThere is no substring of T matching P.")
    print(f"Comparisons = {comparisons}")
    return -1


if __name__ == "__main__":
    T = input("Enter text T    : ").strip()
    P = input("Enter pattern P : ").strip()

    if not T or not P:
        print("Text and pattern must not be empty.")
    elif len(P) > len(T):
        print("Pattern is longer than the text, so there is no match.")
    else:
        kmp_match(T, P)