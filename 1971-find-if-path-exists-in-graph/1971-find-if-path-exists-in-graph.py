class Solution(object):
    def validPath(self, n, edges, source, destination):
        gra = {i :[] for i in range(n)}

        for a,b in edges:
            gra[a].append(b)
            gra[b].append(a)
        
        stack = [source]
        visited = {source}

        while stack:
            node = stack.pop()

            if node == destination:
                return True

            for c in gra[node]:
                if c not in visited:
                    visited.add(c)
                    stack.append(c)          
        
        return False           