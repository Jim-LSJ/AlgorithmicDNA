def mst_kruskal(n, edges):
    # Time complexity = O(E log E + alpha(V)), Space complexity = O(V + E)
    parent = [i for i in range(n)]

    def find(i):
        if parent[i] != i:
            parent[i] = find(parent[i])
        return parent[i]

    def union(i, j):
        root_i = find(i)
        root_j = find(j)
        if root_i == root_j:
            return False
        else:
            parent[root_j] = root_i
            return True

    edges.sort(key=lambda edge: edge[2])  # sort by cost

    edge_count = 0
    min_cost = 0
    for u, v, cost in edges:
        if union(u, v):
            min_cost += cost
            edge_count += 1

        if edge_count == n - 1:  # connected n nodes with n-1 edges
            break

    return min_cost if edge_count == n - 1 else -1
