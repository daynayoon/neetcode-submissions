class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        adj = [[] for i in range(n)]
        for a, b in edges:
            adj[a].append(b)
            adj[b].append(a)

        seen = set()

        def dfs(node):
            if node in seen:
                return
            seen.add(node)
            for nei in adj[node]:
                if nei not in seen:
                    dfs(nei)

        count = 0
        for i in range(n):
            if i not in seen:
                dfs(i)
                count += 1

        return count