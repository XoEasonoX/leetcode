from collections import deque 
class Solution(object):
    def islandPerimeter(self, grid):
        """
        :type grid: List[List[int]]
        :rtype: int
        """
        queue = deque()
        m = len(grid)
        n = len(grid[0])
        pmt = 0
        dire = [
            (-1,0),
            (1,0),
            (0,1),
            (0,-1)
        ]
        for i in range(m):
            for j in range(n):
                if grid[i][j] == 1:
                    queue.append((i,j))
        
        while queue:
            x,y = queue.popleft()
            for k in range(4):
                dx,dy = dire[k]
                nx = dx + x
                ny = dy + y
                if  0 <= nx < m and 0 <= ny < n:
                    if grid[nx][ny] == 0:
                        pmt += 1
                else:
                    pmt += 1
        return pmt   