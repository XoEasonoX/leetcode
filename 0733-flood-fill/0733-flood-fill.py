from collections import deque
class Solution(object):
    def floodFill(self, image, sr, sc, color):
        """
        :type image: List[List[int]]
        :type sr: int
        :type sc: int
        :type color: int
        :rtype: List[List[int]]
        """
        m = len(image)
        n = len(image[0])
        queue = deque()
        water = image[sr][sc]
        dire = [
            (0,1),
            (0,-1),
            (1,0),
            (-1,0)
        ]
        
        if image[sr][sc] == color:
            return image

        queue.append((sr, sc))
        image[sr][sc] = color
        while queue:
            x, y = queue.popleft()
            for k in range(4):    
                dx, dy = dire[k]
                nx = x + dx
                ny = y + dy        
                if 0 <= nx < m and 0 <= ny < n:
                    if image[nx][ny] == water:
                        image[nx][ny] = color
                        queue.append((nx,ny))
        
        return image