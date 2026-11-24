def KMPFailureFunction(P):
    m = len(P)
    f = [0] * m
    i = 1
    j = 0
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


def KMPMatch(T, P):
    n = len(T)
    m = len(P)
    f = KMPFailureFunction(P)
    print(f"Failure Function Table (f) for '{P}': {f}")

    i = 0
    j = 0
    comparisons = 0

    while i < n:
        comparisons += 1
        if P[j] == T[i]:
            print(f"  Match   : T[{i}]='{T[i]}' == P[{j}]='{P[j]}'")
            if j == m - 1:
                print(f"Total Character Comparisons: {comparisons}")
                return i - m + 1
            i += 1
            j += 1
        elif j > 0:
            print(f"  Mismatch: T[{i}]='{T[i]}' != P[{j}]='{P[j]}' -> Shift j to f[{j-1}]={f[j-1]}")
            j = f[j - 1]
        else:
            print(f"  Mismatch: T[{i}]='{T[i]}' != P[{j}]='{P[j]}' -> Advance i to {i+1}")
            i += 1

    print(f"Total Character Comparisons: {comparisons}")
    return "There is no substring of T matching P"


def build_last_table(P):
    last = {}
    for idx, ch in enumerate(P):
        last[ch] = idx
    return last


def BMMatch(T, P):
    n = len(T)
    m = len(P)
    last = build_last_table(P)
    print(f"Last Occurrence Table for '{P}': {last}")

    i = m - 1
    j = m - 1
    comparisons = 0

    while i <= n - 1:
        comparisons += 1
        if P[j] == T[i]:
            print(f"  Match   : T[{i}]='{T[i]}' == P[{j}]='{P[j]}'")
            if j == 0:
                print(f"Total Character Comparisons: {comparisons}")
                return i
            else:
                i -= 1
                j -= 1
        else:
            l = last.get(T[i], -1)
            shift = m - min(j, 1 + l)
            print(f"  Mismatch: T[{i}]='{T[i]}' != P[{j}]='{P[j]}' (last['{T[i]}']={l}) -> Shift i by {shift} to {i + shift}")
            i = i + m - min(j, 1 + l)
            j = m - 1

    print(f"Total Character Comparisons: {comparisons}")
    return "There is no substring of T matching P"


T_kmp = "zzzvzzvzkvzvzzvkzkkvzkvzk"
P_kmp = "vzkvzk"
print("Text (T)   :", T_kmp)
print("Pattern (P):", P_kmp)
res_kmp = KMPMatch(T_kmp, P_kmp)
print("KMP Result :", f"Pattern found at starting index {res_kmp}" if isinstance(res_kmp, int) else res_kmp)

T_bm = "tnnnnneetetnenteetetteetn"
P_bm = "tteetn"
print("Text (T)   :", T_bm)
print("Pattern (P):", P_bm)
res_bm = BMMatch(T_bm, P_bm)
print("BM Result  :", f"Pattern found at starting index {res_bm}" if isinstance(res_bm, int) else res_bm)



