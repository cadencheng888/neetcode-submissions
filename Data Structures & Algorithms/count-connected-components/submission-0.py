class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        adj = {i : [] for i in range(n)}
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)
        components = 0
        visited = set()
        def dfs(node: int):
            if node in visited:
                return
            visited.add(node)
            for nei in adj[node]:
                dfs(nei)
        for i in range(n):
            if i not in visited:
                dfs(i)
                components += 1
        return components
