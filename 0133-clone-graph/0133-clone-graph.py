"""
# Definition for a Node.
class Node(object):
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution(object):
    def cloneGraph(self, node):
        """
        :type node: Node
        :rtype: Node
        """
        """
        cloned = {}

        def dfs(node):
            if node is None:
                return

            if node in cloned:
                return cloned[node]
            
            clone = Node(node.val)
            cloned[node] = clone
        
            for neighbor in node.neighbors:
                clone.neighbors.append(dfs(neighbor))

            return clone
       
        return dfs(node)
        """
        cloned = {}

        def dfs(node):
            if node is None:
                return
            if node in cloned:
                return cloned[node]

            clone = Node(node.val)    
            cloned[node] = clone

            for neighbor in node.neighbors:
                clone.neighbors.append(dfs(neighbor))

            return clone
        return dfs(node)
            