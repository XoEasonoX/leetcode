class Solution(object):
    def validPath(self, n, edges, source, destination):
        graph = {i: [] for i in range(n)}

        for a, b in edges:
            graph[a].append(b)
            graph[b].append(a)

        stack = [source]
        visited = {source}

        while stack:
            node = stack.pop()

            if node == destination:
                return True

            for neighbor in graph[node]:
                if neighbor not in visited:
                    visited.add(neighbor)
                    stack.append(neighbor)

        return False