def connected_components(n, edges):
    # Suppose node id is 0 to n-1
    parent = [i for i in range(n)]

    def find(i):
        if parent[i] != i:
            parent[i] = find(parent[i])
        return parent[i]

    def union(i, j):
        # make root of j become a child of root of i
        parent[find(j)] = find(i)

    for a, b in edges:
        union(a, b)

    unique_root = set()
    for p in parent:
        unique_root.add(find(p))

    return len(unique_root)
