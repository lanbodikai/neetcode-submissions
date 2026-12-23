class Solution:
    def solve(self, board: List[List[str]]) -> None:
        if not board or not board[0]:
            return

        rows, cols = len(board), len(board[0])
        directions = [(1, 0), (0, 1), (-1, 0), (0, -1)]
        seen = set()

        #condition 1 if o isolated then its captured
        #condition2 if group of o, by bfs, is central and not touching edge, then is captured
        #condition 3 skip os that are on the edge
        def bfs(r, c):
            queue = deque([(r, c)])
            seen.add((r, c))

            touch_edge = False
            group = []

            while queue:
                row, col = queue.popleft()
                group.append((row, col))

                if row == 0 or row == rows - 1 or col == 0 or col == cols - 1:
                    touch_edge = True

                
                for x, y in directions:
                    nr, nc = row + x, col + y

                    if ((nr, nc) not in seen and 
                    0 <= nr < rows and 
                    0 <= nc < cols and 
                    board[nr][nc] == "O"):
                        seen.add((nr, nc))
                        queue.append((nr, nc))

            if not touch_edge:
                for row, col in group:
                    board[row][col] = "X"

        for i in range(rows):
            for j in range(cols):
                item = board[i][j]
                if item == "O" and (i,j) not in seen:
                    bfs(i, j)