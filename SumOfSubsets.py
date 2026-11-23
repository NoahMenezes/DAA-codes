def SumOfSubsets(w, m):
    w.sort()
    n = len(w)
    x = [0] * n
    solutions = []

    def backtrack(s, k, r):
        x[k] = 1
        current_subset = [w[i] for i in range(k + 1) if x[i] == 1]
        print("Include:", w[k], "| Subset:", current_subset, "| Sum =", s + w[k], "Remaining =", r - w[k])

        if s + w[k] == m:
            print("Solution Found:", current_subset, "| Vector:", x)
            solutions.append((current_subset, x[:]))
        elif k + 1 < n and s + w[k] + w[k + 1] <= m:
            backtrack(s + w[k], k + 1, r - w[k])
        else:
            print("Prune Left at", w[k], "| Next sum exceeds", m)

        x[k] = 0
        if k + 1 < n and (s + r - w[k] >= m) and (s + w[k + 1] <= m):
            print("Exclude:", w[k], "| Subset:", [w[i] for i in range(k + 1) if x[i] == 1], "| Sum =", s, "Remaining =", r - w[k])
            backtrack(s, k + 1, r - w[k])
        else:
            print("Prune Right at", w[k], "| Bound failed")

    total_sum = sum(w)
    if n > 0 and w[0] <= m <= total_sum:
        backtrack(0, 0, total_sum)

    return solutions


w = [53, 159, 265, 371, 424]
m = 636

print("Original Weights:", *w)
print("Target Sum:", m)
results = SumOfSubsets(w, m)
print("Final Solutions:")
for subset, vector in results:
    print("Subset:", subset, "| Solution Vector:", vector)