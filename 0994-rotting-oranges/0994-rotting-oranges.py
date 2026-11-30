class Solution(object):
    def orangesRotting(self, grid):
        """
        :type grid: List[List[int]]
        :rtype: int
        """
        time = -1
        fresh = 0
        queue = []
        m = len(grid)
        n = len(grid[0])
        directions = [
        (-1, 0),  
        (1, 0),   
        (0, -1),  
        (0, 1)    
        ]
        


        for i in range(m):
            for j in range(n):
                if grid[i][j] == 2:
                    queue.append((i,j))
                if grid[i][j] == 1:
                    fresh += 1

        if fresh == 0 :
            return 0

        while queue :            
            size = len(queue) 
                        
            for _ in range(size):
                i, j = queue.pop(0)
                
                for dir in range(4):
                    di, dj = directions[dir]     
                    x = i + di
                    y = j + dj
                    
                    if 0 <= x < m and 0 <= y < n:
                        if grid[x][y] == 1 :
                            grid[x][y] = 2
                            queue.append((x, y))
                            fresh -= 1
            time += 1

        if fresh == 0:
            return time
        
        return -1 