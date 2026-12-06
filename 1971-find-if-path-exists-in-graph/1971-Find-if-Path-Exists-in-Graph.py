class Solution:
    def validPath(self, n: int, edges: list[list[int]], source: int, destination: int) -> bool:
        if n == 0:
            return False
        if source == destination:
            return True
        
        adj_list = defaultdict(list)
        visited = set()
        queue = deque()

        for u, v in edges:
            adj_list[u].append(v)
            adj_list[v].append(u)
        
        queue.append(source)
        visited.add(source)

        while queue:
            node = queue.popleft()
            if node == destination:
                return True
            
            for neighbor in adj_list[node]:
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append(neighbor)
        
        return False