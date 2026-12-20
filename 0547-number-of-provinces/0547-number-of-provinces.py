from collections import deque
class Solution(object):
    def findCircleNum(self, isConnected):
        """
        :type isConnected: List[List[int]]
        :rtype: int
        """
        n = len(isConnected)
        visited =set()
        num = 0
        queue = deque()
        for i in range(n):

            if i not in visited:
                num += 1
                visited.add(i)
                queue.append(i)

                while queue:
                    x = queue.popleft()

                    for y in range(n):
                        if isConnected[x][y] == 1 and y not in visited:
                            visited.add(y)
                            queue.append(y)
        return num