def combine(n, k):
    results = []

    def backtrack(start, prefix):
        if len(prefix) == k:
            results.append(prefix[:])
            return
        for i in range(start, n + 1):
            prefix.append(i)
            backtrack(i + 1, prefix)
            prefix.pop()

    backtrack(1, [])
    return results
