class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        if not grid or not grid[0]:
            return

        rows, cols = len(grid), len(grid[0])

        directions = [(1, 0), (0, 1), (-1, 0), (0, -1)]
        empty = 2147483647

        queue = deque()

        for row in range(rows):
            for col in range(cols):
                item = grid[row][col]
                if item == 0:
                    queue.append((row, col))

        while queue:
            row, col = queue.popleft()

            for x, y in directions:
                nr, nc = row + x, col + y

                if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == empty:
                    grid[nr][nc] = grid[row][col] + 1
                    queue.append((nr, nc))