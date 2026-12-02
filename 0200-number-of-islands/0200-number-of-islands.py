from collections import deque

class Solution(object):
    def numIslands(self, grid):
        """
        :type grid: List[List[str]]
        :rtype: int
        """
        m =len(grid)
        n = len(grid[0])
        queue = deque()
        island = 0
        dire = [
        (1,0),
        (-1,0),
        (0,1),
        (0,-1)
        ]

        for i in range(m):
            for j in range(n):
                if grid[i][j] == "1":
                    queue.append((i,j))
                    island += 1
                    grid[i][j] = "0"
                    
                    while queue:
                        x, y = queue.popleft()
                        for k in range(4):
                            dx, dy = dire[k]
                            nx = dx + x
                            ny = dy + y
                            if 0 <= nx < m and 0 <= ny < n:
                                if grid[nx][ny] == "1":
                                    grid[nx][ny] = "0"
                                    queue.append((nx,ny))
                                     
        return island                                                   