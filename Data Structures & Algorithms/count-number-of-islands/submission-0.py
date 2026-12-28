class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        from collections import deque

        if not grid:
            return 0

        visited = set()
        islands = 0

        rows = len(grid)
        cols = len(grid[0])

        directions = [
        (1, 0),
        (-1, 0),
        (0, -1),
        (0, 1)
        ]

        for row in range(rows):
            for col in range(cols):

                if grid[row][col] == '1' and (row,col) not in visited:
                    islands +=1


                    queue = deque()
                    queue.append((row,col))
                    visited.add((row,col))

                    while queue:
                        r , c = queue.popleft()
                        for dr,dc in directions:
                            nr = r + dr
                            nc = c + dc


                            if (
                                0 <= nr < rows and
                                0 <= nc < cols and
                                grid[nr][nc] == "1"
                                and (nr,nc) not in visited
                            ):
                                
                                visited.add((nr,nc))
                                queue.append((nr,nc))
        return islands
