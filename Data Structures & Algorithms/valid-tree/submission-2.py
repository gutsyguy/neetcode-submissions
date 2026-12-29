class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        if len(edges) > n - 1: 
            return False

        # adjacency = defaultdict(list)
        adjacency = {i:[] for i in range(n)}

        for edge in edges:
            adjacency[edge[0]].append(edge[1])
            adjacency[edge[1]].append(edge[0])

        q = deque([(0, -1)])
        visited = set()
        visited.add(0)

        while q:
            node, parent = q.popleft()

            for edge in adjacency[node]:
                if edge == parent:
                    continue
                if edge in visited:
                    return False
                
                q.append((edge, node))
                visited.add(edge)

        return len(visited) == n


        