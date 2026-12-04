from collections import deque

class Solution(object):
    def maxAreaOfIsland(self, grid):
        """
        :type grid: List[List[int]]
        :rtype: int
        """
        queue = deque()
        m = len(grid)
        n = len(grid[0])
        area = 0
        max_area = 0
        dire = [
            (0,1),
            (0,-1),
            (1,0),
            (-1,0)
        ]


        for i in range(m):
            for j in range(n):
                if grid[i][j] == 1:
                    queue.append((i,j))
                    grid[i][j] = 0
                    area = 1

                    while queue:
                        x,y = queue.popleft()
                        for k in range(4):
                            dx,dy = dire[k]
                            nx = dx + x
                            ny = dy + y
                            if 0 <= nx < m and 0 <= ny < n:
                                if grid[nx][ny] == 1:
                                    queue.append((nx,ny))
                                    grid[nx][ny] = 0
                                    area += 1
                    max_area = max(area , max_area)
        return max_area