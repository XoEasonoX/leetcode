from collections import defaultdict

class Solution(object):
    def calcEquation(self, equations, values, queries):
        """
        :type equations: List[List[str]]
        :type values: List[float]
        :type queries: List[List[str]]
        :rtype: List[float]
        """
        def dfs(node, target, visited, product):

            if node == target:
                return product

            for neighbor, weight in graph[node]:
                if neighbor not in visited:
                    visited.add(neighbor)

                    result = dfs(neighbor, target, visited, product * weight)

                    if result != -1.0:
                        return result

            return -1.0
        
        graph = defaultdict(list)
        
        for (a, b), value in zip(equations, values):
            graph[a].append((b,value))
            graph[b].append((a,(1/value)))

        rslt = []
        for i in range(len(queries)):
            if queries[i][0] not in graph or queries[i][1] not in graph:
                rslt.append(-1.0)
            else:
                rslt.append(dfs(queries[i][0], queries[i][1], {queries[i][0]}, 1))
        
        return rslt
        
