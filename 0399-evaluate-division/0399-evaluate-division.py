from collections import defaultdict, deque

class Solution:
    def calcEquation(self, equations: List[List[str]], values: List[float], queries: List[List[str]]) -> List[float]:
        # 1. Weighted Directed Graph banao
        graph = defaultdict(list)
        for (a, b), val in zip(equations, values):
            graph[a].append((b, val))
            graph[b].append((a, 1.0 / val))
            
        # 2. BFS helper function ek query (start / target) solve karne ke liye
        def bfs(start, target):
            # Agar dono mein se koi variable graph mein hai hi nahi
            if start not in graph or target not in graph:
                return -1.0
            # Agar same defined variable hai (e.g., a / a)
            if start == target:
                return 1.0
                
            queue = deque([(start, 1.0)])
            visited = {start}
            
            while queue:
                curr_node, curr_prod = queue.popleft()
                
                if curr_node == target:
                    return curr_prod
                    
                for neighbor, weight in graph[curr_node]:
                    if neighbor not in visited:
                        visited.add(neighbor)
                        queue.append((neighbor, curr_prod * weight))
                        
            # Agar start se target tak koi path nahi mila
            return -1.0
            
        # 3. Saari queries ke answers collect karo
        return [bfs(c, d) for c, d in queries]