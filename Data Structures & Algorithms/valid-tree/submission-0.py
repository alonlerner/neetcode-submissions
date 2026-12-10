class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        neighbors = {i: [] for i in range(n)}
        for n1, n2 in edges:
            neighbors[n1].append(n2)
            neighbors[n2].append(n1)

        visited = {0}
        stack = [(0, -1)]
        while stack:
            print(stack)
            node, prev = stack.pop()
            for neighbor in neighbors[node]:
                if neighbor != prev:
                    if neighbor in visited:
                        return False
                    else:
                        visited.add(neighbor)
                        stack.append((neighbor, node))
        return len(visited) == n
