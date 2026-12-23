class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        if not grid and not grid[0]:
            return 0

        rows, cols = len(grid), len(grid[0])
        fresh = 0
        count = 0
        queue = deque()

        directions = [(1, 0), (0, 1), (-1, 0), (0, -1)]
        for row in range(rows):
            for col in range(cols):
                item = grid[row][col]
                if item == 2:
                    queue.append((row, col))
                elif item == 1:
                    fresh += 1
        
        while queue and fresh > 0:
            for _ in range(len(queue)):
                row, col = queue.popleft()

                for x, y in directions:
                    nr, nc = row + x, col + y

                    if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 1:
                        grid[nr][nc] = 2
                        fresh -= 1
                        queue.append((nr, nc))
            count += 1

        return count if fresh == 0 else -1