class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        par = [i for i in range(n)]
        rank = [1] * n

        def find(node):
            res = node

            while res != par[res]:
                par[res] = par[par[res]]
                res  = par[res]

            return res


        res = 0

        def union(node1, node2):
            n1, n2 = find(node1), find(node2)

            if n1 == n2:
                return 0

            if rank[n1] > rank[n2]:
                par[n2] = n1
                rank[n1] += rank[n2]
            else:
                par[n1] = n2
                rank[n2] += rank[n1]

            return 1

        for n1, n2 in edges:
            n -= union(n1, n2)

        return n

        
        