class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:

        ROWS, COLS = len(grid), len(grid[0])
        rotten = deque()
        # visit = set()
        time = 0
        fresh = 0
        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 1:
                    fresh += 1
                elif grid[r][c] == 2:
                    rotten.append((r,c))
        

        while rotten and fresh:
            for _ in range(len(rotten)):

                r,c = rotten.popleft()
                grid[r][c] = 2
                directions = [[1,0],[0,1],[-1,0],[0,-1]]
                for dr,dc in directions:
                    nr = r +dr
                    nc = c + dc
                    if nr < 0 or nc < 0 or nr >= ROWS or nc >= COLS or grid[nr][nc] != 1:
                        continue
                    # visit.add((r,c))
                    grid[nr][nc] = 2
                    rotten.append((nr,nc))
                    fresh -= 1
            time += 1
        return time if fresh == 0 else -1
                    




        