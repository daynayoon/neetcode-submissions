class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        # Union-Find
        # find(x): finding the parent of the group x belongs
        # union(a, b): merge two groups those a and b are in

        # connect the edge by the order of input
        # return the edge that already in the same group

        n = len(edges)
        # themselves is its parent at first
        parent = list(range(n+1)) # [0, 1, 2, 3, 4, 5]
        rank = [1] * (n + 1) # size of group

        def find(x):
            # when x is not parent itself
            if x != parent[x]:
                parent[x] = find(parent[x]) # look for the parent
            return parent[x]

        def union(a, b):
            ra, rb = find(a), find(b)
            if ra == rb:
                return False # already in cycle
            if rank[ra] < rank[rb]:
                # make rank of ra larger
                ra, rb = rb, ra
            parent[rb] = ra # update parent
            rank[ra] += rank[rb]
            return True

        for a, b in edges:
            if not union(a, b):
                return [a, b]
    
